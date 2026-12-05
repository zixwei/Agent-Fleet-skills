# Edge AI on microcontrollers (TinyML)

Use this file to decide whether a machine-learning model belongs on a microcontroller, and then to collect data on the device, extract features, choose and quantize a model, run it with LiteRT for Microcontrollers (TensorFlow Lite Micro) or a vendor tool, size its memory, measure latency and energy, and update it in the field. Elsewhere: MCU and module choice in `microcontrollers/references/mcu-selection.md` and `microcontrollers/references/esp-family.md`; IMUs and motion sensors in `peripherals/references/imu-and-motion.md`; microphones and audio in `peripherals/references/storage-audio-and-timekeeping.md`; ESP-IDF and STM32Cube projects in `embedded-firmware/references/vendor-sdks.md`; task priorities and stacks in `embedded-firmware/references/rtos-and-zephyr.md`; guarded OTA in `embedded-firmware/references/webui-and-ota.md`; host tests in `embedded-firmware/references/testing-and-release.md`. The converter script is `embedded-firmware/scripts/tflite_to_c_array.py`.

## Quick rules

- Build a non-ML baseline first (threshold, band energy, Goertzel, simple statistics). Ship a model only when it beats the baseline on data from the real device.
- Never make a model the only safety function. Hard limits, interlocks and watchdogs stay in plain code and hardware.
- Collect training data with the production sensor, mounting, sample rate, gain and enclosure. Data from a different board is a different dataset.
- Split train, validation and test sets by device, session or day, never by overlapping windows of the same recording.
- Run the same feature-extraction code on the host and on the device, and compare device features with host features number by number.
- Quantize to int8 with a representative dataset of about 100 to 500 real samples (LiteRT guidance), covering every class and operating condition.
- Check the int8 model's accuracy on the host before flashing anything. Compare it with the float model on the same test set.
- Declare model data `const` and aligned to 16 bytes so it stays in flash and the interpreter can use it in place. Use `scripts/tflite_to_c_array.py`, not raw `xxd -i`.
- Register only the operators the model uses (`MicroMutableOpResolver<N>`). Generate the list from the model, do not guess it.
- Size the tensor arena by measurement: start large, call `AllocateTensors()`, read `arena_used_bytes()`, then set the arena to that value plus margin.
- Keep the arena in internal SRAM when it fits. On ESP32-S3 an arena in PSRAM made person detection slower (54 ms against 47 ms, ESP-NN README).
- Pin every framework version. TFLM has no tagged releases on GitHub: record the commit, or the version of the vendor component that wraps it.
- Run inference in its own task at a priority below the control loop. A slow `Invoke()` must never delay outputs or watchdog feeding.
- Measure latency with a cycle counter or microsecond timer around `Invoke()`, and energy with a power analyser on the supply, under the real clock and cache settings.
- Version the model like firmware: model ID, training data version, input shape and quantization parameters, checked at boot.
- Treat a model received over the air as untrusted input: authenticate it, check its header and CRC, and fall back to the previous model if a self-test fails.

## 1. When a model is worth it

A model on an MCU costs data collection, labelling, a training pipeline, flash and RAM, latency, and a validation effort that never ends because field conditions drift. It pays off when the pattern is real but hard to write as rules.

| Problem | Try first | Use a model when |
|---|---|---|
| Detect a loud event, a level, a threshold crossing | Comparator, RMS, hysteresis | Never; a model adds nothing |
| Detect a tone or a known frequency | Goertzel filter, FFT bin energy | Background noise shares the band and rules give too many false alarms |
| Machine health from vibration | RMS, crest factor, kurtosis, band energies against limits | Faults show up as changes in spectral shape that fixed limits miss; there is plenty of normal data and little fault data (anomaly detection) |
| Recognise spoken keywords | Vendor wake-word engine (for example ESP-SR on ESP32-S3) | You need your own words or language |
| Classify gestures or activities from an IMU | Thresholds on angle and acceleration | Classes differ in sequence and timing, not in single values |
| Count people or detect presence with a camera | PIR, radar, ToF | You need the image content, and a low resolution is acceptable |

Rules (common practice):

- Write down the decision the model makes, the cost of a false alarm and of a miss, and the latency limit before collecting data.
- Keep the baseline running beside the model in the first field units and log both; it tells you whether the model earns its flash.
- A sensor or mounting change after training means new data. Plan for it in the product schedule.

## 2. The pipeline

| Stage | Output | Where it runs | Section |
|---|---|---|---|
| Collect raw data on the device | Recordings with metadata | Device plus host logger | 3 |
| Label | Labelled events and windows | Host | 4 |
| Extract features | Feature arrays | Host and device (same code) | 5 |
| Train and choose the model | Float model | Host | 6 |
| Quantize and convert | int8 `.tflite` (or vendor format) | Host | 9 |
| Integrate | Firmware with model, resolver, arena | Device | 10 |
| Validate on the device | Accuracy, latency, memory, energy | Device plus host | 11 |
| Update in the field | Versioned model image | Device | 12 |

Keep every stage in version control, including the training script's random seeds. A model you cannot rebuild is a model you cannot fix.

## 3. Collect data on the device

- Use the production hardware: the same sensor part number, the same analog front end and anti-alias filter, the same sample rate and gain, the same mounting torque and enclosure. A microphone behind a grille, or an accelerometer on a plastic standoff, changes the signal.
- Write a logger firmware that streams raw samples over USB CDC, UART or Wi-Fi, or records to SD, with a header per file: device ID, firmware version, sensor configuration (rate, range, filter), start time and operating condition (common practice).
- Store audio as 16-bit mono WAV at the rate the model will use. The LiteRT micro_speech example uses 16 kHz, 16-bit signed PCM, mono.
- Store IMU and vibration data in raw counts with the sample rate and full-scale range in the header.
- Record the negatives on purpose: silence, background noise, other speech, idle machines, the machine running normally at every load and speed, transport and handling. Most field errors come from conditions nobody recorded.
- Record across units, days, temperatures and installers. Three boards recorded for one hour each beat one board recorded for three hours (common practice).
- Check each file for clipping, dropped samples (add a sequence counter) and mains hum.

Split rules:

- Split by recording session, device or day. Windows cut from the same recording overlap and leak into both sets, which inflates test accuracy.
- Keep a test set that nobody tunes on. Use the validation set for model and threshold choices.
- Keep a field set from the first installed units, labelled later, to measure drift.

## 4. Label

- Write a one-page labelling guide: what counts as each class, how to mark start and end, what to do with overlaps and doubtful cases. Two people labelling the same files should agree.
- Label events first (start and end time, class), then cut windows from the labels by script. Windows that straddle an event boundary get the label your guide says, consistently.
- Include an "unknown" class for keyword spotting and other closed-set classifiers. The MLPerf Tiny keyword spotting benchmark uses 10 words plus "unknown" and "silence", 12 classes in total.
- For anomaly detection, train only on normal data. The MLPerf Tiny anomaly benchmark trains its autoencoder on normal machine sounds and scores test clips by reconstruction error.
- Balance classes by collecting more of the rare class, by weighting the loss, or by augmentation (time shift, added background noise, small gain changes). Do not duplicate test data into training.
- Tools: Edge Impulse Studio handles upload, labelling and splitting in one place; a spreadsheet plus scripts works for small projects.

## 5. Extract features

Features shrink the raw signal into a form a small model can learn from. The feature code is part of the model: any difference between the host version used for training and the device version shows up as lost accuracy.

| Signal | Typical features | Parameters (example) | Device cost |
|---|---|---|---|
| Speech, audio events | Log mel filterbank or MFCC per frame, stacked into a 2-D array | 16 kHz; 30 ms window, 20 ms stride; 40 filterbank channels (micro_speech) or 10 MFCCs (MLPerf KWS, 49 × 10 input) | FFT per frame plus filterbank; small on any Cortex-M4 / ESP32 |
| Machine sound | Log mel spectrogram | 128 mel bands, 32 ms frames, sliding window of 5 frames = 640 inputs (MLPerf Tiny anomaly benchmark) | As above |
| Vibration (accelerometer) | Window of N samples, FFT magnitude in bands, RMS, crest factor, kurtosis | N = 256 to 1024 samples, 50 % overlap (common practice) | FFT per window |
| Gesture, activity (IMU) | Raw 6-axis windows, normalised; or per-axis statistics | 1 to 2 s windows at 50 to 200 Hz (common practice) | Very small |
| Low-resolution camera | Grayscale image, scaled and normalised | Model-specific | Image capture dominates |

### 5.1 Audio front end in detail

The micro_speech example in the tflite-micro repository builds its features as follows (README): Hann window, FFT with auto-scaling, power spectrum, a 40-band filterbank, square root, noise reduction by spectral subtraction, per-channel gain control (PCAN), log scaling, conversion to int8. Each 30 ms frame of 480 samples yields 40 values; 49 frames make one 49 × 40 input.

Frame count for a 1 s window (computed): frames = floor((16 000 − 480) / 320) + 1 = 49, with 480 samples per window and 320 per stride. The FFT length is the next power of two at or above 480, so 512.

That example runs the front end itself as a small TFLM model (`audio_preprocessor`, with int8 and float32 outputs), so the host training pipeline and the device compute the same features from the same graph. Use this approach, or a C implementation whose output you compare with the Python version on recorded files.

MFCC on Cortex-M: CMSIS-DSP provides `arm_mfcc_f32` (and Q15 / Q31 versions) with an init function that takes the FFT length, the number of mel filters and DCT outputs, and coefficient tables; a Python script in the CMSIS-DSP repository generates the window, filter and DCT tables. Use the size-specific init functions (`arm_mfcc_init_512_f32` and so on) when the FFT length is fixed, so the library does not link every FFT table (CMSIS-DSP documentation).

### 5.2 Rules for features

- Fix the sample rate, window, stride, scaling and clipping in one shared definition file used by the training script and the firmware (for example a JSON file the build turns into a C header).
- Dump features from the device for a few recorded files and compare them with the host features. Differences above the int8 step size mean a bug (common practice).
- Normalise with constants computed from the training set, stored with the model, not per window on the device, unless the training did the same.
- Count the front end in the latency and memory budget. For audio it runs every stride (every 20 ms above) whether or not inference runs.

## 6. Choose the model

| Task | Starting architecture | Published size |
|---|---|---|
| Keyword spotting, two words | micro_speech model (fully connected and softmax ops) | under 20 kB (micro_speech README) |
| Keyword spotting, 10 words | DS-CNN (depthwise separable CNN) | 38.6 k parameters, 52.5 KB TFLite, 91.6 % int8 accuracy on Speech Commands v2 (MLPerf Tiny paper) |
| Machine-sound or vibration anomaly | Fully connected autoencoder | MLPerf Tiny: 640 inputs, four 128-unit layers each side, bottleneck 8, 270 KB TFLite; AUC 0.86 int8 against a 0.85 target |
| IMU gestures | Small 1-D CNN or dense network on windows | Typically tens of kB (common practice) |
| Person detection | MobileNet-class CNN at low resolution | TFLM person_detection example: 54 ms on ESP32-S3 at 240 MHz with ESP-NN |
| Tabular sensor data | Decision tree, random forest, gradient boosting, k-means, isolation forest | Converted by ST Edge AI Core (scikit-learn through ONNX) or the Edge Impulse EON compiler (scikit-learn, LightGBM, XGBoost) |

Selection rules:

- Start with the smallest published architecture for the task and grow it only while validation accuracy improves. The LiteRT documentation suggests trying the largest model that fits once the pipeline works, because small models underfit.
- Use operators that the runtime supports and the target accelerates. ESP-NN optimises add, multiply, convolution, depthwise convolution, max and average pooling, fully connected, ReLU6 / PReLU and softmax (ESP-NN README); CMSIS-NN covers Conv2D, DepthwiseConv2D, TransposeConv2D, fully connected, batch matmul, add, mul, pooling, softmax, LSTM, SVDF, pad and transpose (CMSIS-NN README). An operator outside the list runs as a slow reference kernel or fails to load.
- Prefer ReLU or ReLU6 activations; they quantize cleanly (common practice).
- Count MACs as well as parameters. Latency follows MACs; flash follows parameters.
- Vision models at 224 × 224 are too slow for interactive use on an MCU without an NPU: MobileNetV3-Small int8 took 1434 ms per frame on ESP32-S3 with ESP-NN and 26 000 ms without (ESP-NN README, arena in PSRAM).

## 7. Frameworks and tools (status as of October 2026)

| Tool | What it is | Status and notes |
|---|---|---|
| LiteRT for Microcontrollers (TensorFlow Lite Micro, TFLM) | C++17 interpreter for `.tflite` models on 32-bit MCUs; no OS, no dynamic allocation | Google renamed TensorFlow Lite to LiteRT on 4 September 2024; the `.tflite` format did not change. The microcontroller page now says "LiteRT for Microcontrollers" (updated 2026-05-28); code stays in `github.com/tensorflow/tflite-micro` with the TFLM API. The core runtime fits in 16 KB on a Cortex-M3. No on-device training. No tagged GitHub releases: pin a commit. |
| ESP-NN | Optimised kernels for Espressif chips used by TFLM | Assembly with vector instructions on ESP32-S3; PIE/QACC SIMD on ESP32-P4 (work in progress); generic C optimisations on ESP32 and ESP32-C3. Enabled by `-DESP_NN`; menuconfig chooses optimised or ANSI C kernels. |
| esp-tflite-micro | TFLM packaged as an ESP-IDF component (`espressif/esp-tflite-micro`) with hello_world, micro_speech and person_detection | Supports ESP-IDF v5.1 to v6.0 release branches; tracks upstream TFLM "from time to time". |
| ESP-DL | Espressif's own inference library with its `.espdl` model format | Version 3.x (README news mentions v3.3.1 in April 2026 for per-channel quantization). Models are quantized with ESP-PPQ (`pip install esp-ppq`) from ONNX; PyTorch and TensorFlow models go through ONNX first. Requires ESP-IDF v5.3 or later. Performance data is published for ESP32-S3 and ESP32-P4. |
| CMSIS-NN | Arm's int8 / int16 kernels for Cortex-M (plain C, DSP extension, MVE / Helium) | Bit-exact with TFLite reference kernels; follows TFLM where references differ. TFLM can build with it as its optimised Cortex-M kernels. About two releases per year. |
| ST Edge AI Core and STM32Cube AI Studio | ST's model compiler (CLI `stedgeai` with `analyze`, `validate`, `generate`, `supported-ops`) and its desktop front end | X-CUBE-AI is marked NRND; ST lists STM32Cube AI Studio (STEDGEAI-CUBEAI) as the replacement, built on ST Edge AI Core (documentation describes version 4.0.0). Inputs: Keras, TFLite / LiteRT, ONNX (PyTorch, MATLAB), scikit-learn via ONNX, QKeras / Larq down to 1-bit. Targets STM32 MCUs and the Neural-ART NPU (STM32N6), with CPU fallback for unsupported operators. |
| Edge Impulse | Hosted pipeline: data ingestion, labelling, DSP blocks, training, EON compiler, deployment as C++ library, Arduino library, WebAssembly or Python | Qualcomm announced the acquisition on 10 March 2025; Edge Impulse states it continues to support other vendors' MCUs, CPUs, GPUs and NPUs. Free Developer plan (deployment to up to 1000 devices, per the FAQ). EON compiler claims 25 to 65 % less RAM and 10 to 35 % less flash than LiteRT with the same accuracy. |
| microTVM (Apache TVM) | Ahead-of-time compiler flow for bare-metal targets | Phased out: the TVM maintainers stated in November 2024 that the micro flow is not actively maintained and remains only in TVM 0.18.0 and earlier. Do not start new work on it. |
| Arm Vela | Compiler that turns an int8 `.tflite` (or TOSA) model into Ethos-U NPU command streams | Version 5.2.0, released 3 September 2026 (PyPI `ethos-u-vela`). Supports Ethos-U55, U65 and U85. NPU parts become custom operators in the output `.tflite`; the rest stays on the CPU. |
| ExecuTorch Arm Ethos-U backend | PyTorch path to Ethos-U55 / U65 / U85 via TOSA and Vela | Documented in ExecuTorch 1.5; integer-only; post-training quantization and QAT. |

Choosing (common practice):

- ESP32-S3 or ESP32-P4 with a model from TensorFlow / Keras: esp-tflite-micro with ESP-NN. With an ONNX or PyTorch model, or Espressif's model zoo: ESP-DL.
- STM32: ST Edge AI Core (through STM32Cube AI Studio or the CLI) gives the best RAM / flash reports and validation on target; TFLM with CMSIS-NN keeps the code portable to other vendors.
- Cortex-M from other vendors (nRF, RP2350, SAM, NXP without NPU): TFLM with CMSIS-NN.
- No ML team and a short schedule: Edge Impulse, then export the C++ library and own it in your repository.

## 8. MCUs with neural processing units

| Part family | CPU | NPU | Notes |
|---|---|---|---|
| ST STM32N6 | Cortex-M55 at 800 MHz (Helium) | ST Neural-ART accelerator (ST's own design), up to 600 GOPS at 1 GHz | 4.2 MB contiguous on-chip RAM; ISP and MIPI CSI-2 camera input; tools: ST Edge AI Core |
| Alif Ensemble (E1, E3, E5, E7) | Up to two Cortex-M55 at up to 400 MHz; E5 / E7 add Cortex-A32 at 800 MHz | Up to two Arm Ethos-U55 at up to 400 MHz, "250+ GOPS" | 128 KB to 13.5 MB SRAM, MRAM non-volatile memory |
| NXP MCX N94x / N54x | Dual Cortex-M33 at 150 MHz | NXP eIQ Neutron NPU | 512 KB SRAM; NXP eIQ tools |
| Renesas RA8P1 | Cortex-M85 at up to 1 GHz, plus Cortex-M33 at 250 MHz on dual-core parts | Arm Ethos-U55, 256 GOPS at 500 MHz | 2 MB SRAM |

Arm Ethos-U family (Arm product pages): Ethos-U55 pairs with Cortex-M55 or M85; Ethos-U85 scales from 128 to 2048 MACs per cycle, up to 4 TOPS at 1 GHz, adds native support for transformer networks, and works with Cortex-M or Cortex-A hosts using the same toolchain.

When an NPU pays off:

- Vision and larger audio models where a CPU run takes hundreds of milliseconds or more.
- Battery products that must run inference often: an NPU finishes sooner and lets the chip sleep.
- Check operator coverage first. Operators the NPU compiler cannot map run on the CPU, and one unsupported layer in the middle of a network can split it into slow CPU and NPU segments with tensor copies between them. Run the vendor compiler (Vela, ST Edge AI Core) on the real model before choosing the chip.

## 9. Int8 post-training quantization

### 9.1 The scheme

LiteRT's 8-bit specification: real_value = (int8_value − zero_point) × scale.

- Weights: symmetric, zero point 0, range [−127, 127]. Conv2D and DepthwiseConv2D weights use one scale per output channel (per-axis); this keeps accuracy when channels have different ranges.
- Activations and inputs: one scale per tensor, asymmetric, range [−128, 127].
- Bias: int32, scale = input scale × weight scale, zero point 0.
- int8 replaces the older uint8 scheme. A "16x8" mode (16-bit activations, 8-bit weights) improves accuracy at a speed cost and is experimental.

Worked example (computed): an input tensor with scale 0.05 and zero point −10 maps the real value 1.0 to q = round(1.0 / 0.05) + (−10) = 10, and its representable range is (−128 + 10) × 0.05 = −5.90 to (127 + 10) × 0.05 = 6.85. Values outside clip, so check that the representative data covers the real input range.

### 9.2 Convert with a representative dataset

```python
import numpy as np
import tensorflow as tf

calib = np.load("calib_features.npy")          # features computed by the device pipeline, all classes

def representative_dataset():
    for x in calib[:300]:                      # LiteRT guidance: about 100 to 500 samples
        yield [x[np.newaxis, ...].astype(np.float32)]

converter = tf.lite.TFLiteConverter.from_keras_model(model)
converter.optimizations = [tf.lite.Optimize.DEFAULT]
converter.representative_dataset = representative_dataset
converter.target_spec.supported_ops = [tf.lite.OpsSet.TFLITE_BUILTINS_INT8]   # fail if an op cannot be int8
converter.inference_input_type = tf.int8
converter.inference_output_type = tf.int8
with open("kws_int8.tflite", "wb") as f:
    f.write(converter.convert())
```

Rules:

- Draw the representative samples from real device recordings, through the device feature code, across classes, gains, noise levels and temperatures. Random noise or a single class gives wrong activation ranges.
- `TFLITE_BUILTINS_INT8` makes conversion fail when an operator has no int8 version, instead of leaving a float island that the MCU runs slowly or not at all.
- Evaluate the int8 model with the LiteRT Python interpreter on the test set and compare it with the float model. LiteRT lists full-integer quantization as 4 times smaller and 3 times or more faster on CPU; the accuracy cost depends on the model.
- If int8 loses too much, in order: improve the representative set, retrain with quantization-aware training, try the 16x8 mode if the target supports it, or widen the narrowest layers.
- ESP-DL uses its own quantizer (ESP-PPQ) and ST Edge AI Core accepts TFLite int8 or ONNX QDQ models; the same representative-data rules apply.

### 9.3 Quantize inputs and dequantize outputs in firmware

```cpp
TfLiteTensor* in = interpreter->input(0);
const float s = in->params.scale;
const int zp = in->params.zero_point;
for (int i = 0; i < n; ++i) {
  int q = static_cast<int>(lroundf(x[i] / s)) + zp;
  in->data.int8[i] = static_cast<int8_t>(q < -128 ? -128 : (q > 127 ? 127 : q));
}
// ... Invoke() ...
TfLiteTensor* out = interpreter->output(0);
float p0 = (out->data.int8[0] - out->params.zero_point) * out->params.scale;
```

Read scale and zero point from the tensor at run time, never from constants typed into the code: they change with every retraining. When the feature front end already produces int8 in the model's input scale (micro_speech), copy the features directly.

## 10. Integrate LiteRT for Microcontrollers

### 10.1 Put the model in flash

```sh
python3 scripts/tflite_to_c_array.py kws_int8.tflite -o main/model_data.h --name g_kws_model
python3 scripts/tflite_to_c_array.py kws_int8.tflite -o main/model_data.h --source main/model_data.cc \
        --name g_kws_model --max-bytes 262144 --strict      # header + source, flash budget, fail if not TFLite
```

The script writes `alignas(16) const unsigned char g_kws_model[]`, its length, a CRC-32 constant for a boot check and the file's SHA-256 in a comment. It checks the FlatBuffer identifier "TFL3" at byte offset 4, can fail the build when the model outgrows a flash budget, and has a `--check` mode for CI that fails when the committed header no longer matches the `.tflite` file. TFLM's own generator also emits `alignas(16)` arrays, and the LiteRT documentation tells you to make `xxd -i` output `const` (`xxd` does neither by default). Run `--help` for the configuration options (flag, `boulder.toml` section `[tflite_to_c_array]`, environment).

### 10.2 Set up the interpreter

```cpp
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
#include "tensorflow/lite/schema/schema_generated.h"
#include "model_data.h"                          // generated by tflite_to_c_array.py

namespace {
constexpr size_t kArenaSize = 96 * 1024;         // step 1: generous; shrink after measuring (10.3)
alignas(16) uint8_t g_arena[kArenaSize];
tflite::MicroInterpreter* g_ml = nullptr;
}

bool ml_init() {
  const tflite::Model* model = tflite::GetModel(g_kws_model);
  if (model->version() != TFLITE_SCHEMA_VERSION) return false;

  static tflite::MicroMutableOpResolver<6> resolver;     // exactly the ops this model uses
  if (resolver.AddConv2D() != kTfLiteOk || resolver.AddDepthwiseConv2D() != kTfLiteOk ||
      resolver.AddAveragePool2D() != kTfLiteOk || resolver.AddReshape() != kTfLiteOk ||
      resolver.AddFullyConnected() != kTfLiteOk || resolver.AddSoftmax() != kTfLiteOk) {
    return false;
  }
  static tflite::MicroInterpreter interpreter(model, resolver, g_arena, kArenaSize);
  if (interpreter.AllocateTensors() != kTfLiteOk) return false;   // fails on a missing op or a small arena
  printf("ML arena: %u of %u bytes used\n",
         (unsigned)interpreter.arena_used_bytes(), (unsigned)kArenaSize);
  g_ml = &interpreter;
  return true;
}
```

- The template argument of `MicroMutableOpResolver` is the number of operators; each `Add...()` returns a status. The upstream micro_speech test registers four operators for its model and 18 for the audio preprocessor.
- Get the operator list from the model, not from memory: tflite-micro has a generator (`tensorflow/lite/micro/tools/gen_micro_mutable_op_resolver`) that writes a `gen_micro_mutable_op_resolver.h` header for one or more `.tflite` files. Registering every operator wastes flash; missing one makes `AllocateTensors()` fail.
- `GetModel()` only interprets the buffer; it does not authenticate it. Model integrity checks belong to your update path (section 12).
- Keep the interpreter, resolver and arena static. TFLM does no dynamic allocation; everything it needs comes from the arena.

### 10.3 Size the tensor arena

The arena holds input, output and intermediate tensors (planned so that buffers are reused) plus persistent data such as operator state. Its size has no fixed relation to the model's flash size.

1. Build with a generous arena (what the RAM map allows).
2. Call `AllocateTensors()` and print `arena_used_bytes()`. The TFLM header calls this the optimal arena size, available only after `AllocateTensors()`; if the arena buffer is not 16-byte aligned, add 16 bytes.
3. Set `kArenaSize` to the measured value plus a margin, for example 10 % or 1 KB, whichever is larger (common practice), rebuild, and confirm `AllocateTensors()` still succeeds.
4. Repeat after every model change, kernel library change (CMSIS-NN / ESP-NN kernels can need scratch buffers the reference kernels do not) or TFLM update.
5. For a breakdown by category, replace `MicroInterpreter` with `RecordingMicroInterpreter` and call `PrintAllocations()` on its allocator (TFLM memory-management documentation). This costs extra RAM; use it on the bench only.

Placement: internal SRAM is fastest. On ESP32-S3, put the arena in PSRAM only when it does not fit internally, and measure the cost (person detection 47 ms with an internal arena, 54 ms with the arena in PSRAM, ESP-NN README). Allocate it once at boot with `heap_caps_aligned_alloc(16, size, MALLOC_CAP_SPIRAM)` and pass the pointer to the interpreter.

### 10.4 Structure the firmware around inference

- Capture: I2S or ADC with DMA into a ring buffer, in a task or ISR at high priority.
- Features: computed per frame or window in the capture path or a middle-priority task, written into a feature buffer.
- Inference: a separate low-priority task that waits on a notification, copies the latest features into the input tensor, calls `Invoke()`, and posts the result. The control loop reads results as messages; it never waits for inference.
- Post-processing: average scores over several inferences, apply a threshold, and add a refractory time after a detection (common practice). Tune thresholds on the validation set, then measure false alarms per hour on long background recordings.
- Watchdog: feed it from the inference task only after `Invoke()` returns, and size the timeout above the measured worst-case latency (`embedded-firmware/references/architecture.md`).

## 11. Measure latency, memory and energy

### 11.1 Latency

```cpp
// ESP-IDF
int64_t t0 = esp_timer_get_time();
TfLiteStatus st = g_ml->Invoke();
int64_t us = esp_timer_get_time() - t0;

// Cortex-M3 / M4 / M7 (no cycle counter on Cortex-M0 / M0+)
CoreDebug->DEMCR |= CoreDebug_DEMCR_TRCENA_Msk;
DWT->CYCCNT = 0;
DWT->CTRL |= DWT_CTRL_CYCCNTENA_Msk;
uint32_t c0 = DWT->CYCCNT;  g_ml->Invoke();  uint32_t cycles = DWT->CYCCNT - c0;
```

- Measure on the final clock, cache, flash-mode and PSRAM settings, with the radio running if it runs in the product. Report minimum, mean and maximum over at least 100 runs (common practice).
- Per-operator time: pass a `tflite::MicroProfiler` to the interpreter constructor; it records begin and end ticks per operator (up to 4096 events) and prints them with `Log()`, `LogCsv()` or `LogTicksPerTagCsv()`. The slowest operator tells you whether an optimised kernel is missing.
- Check that the optimised kernels are active: ESP-NN changed person detection on ESP32-S3 from 2300 ms to 54 ms. In Espressif's table the build without ESP-NN is 8 to 42 times slower depending on the chip, so a forgotten `-DESP_NN` (or a TFLM build without CMSIS-NN on Cortex-M) shows up at once in the timing.

### 11.2 Memory

- Flash: model bytes (the script reports them) plus interpreter and kernel code; read it from the linker map or `idf.py size-components`.
- RAM: arena + feature buffers + capture buffers + task stacks. Write the budget in the README next to the measured numbers.

### 11.3 Energy

Energy per inference: E = V × I × t, measured at the supply with a power analyser or source-measure unit that samples fast enough to resolve the inference burst.

Worked example (illustrative numbers, not measurements): at 3.3 V, an extra 40 mA for 10 ms costs 3.3 × 0.040 × 0.010 = 1.32 mJ per inference. A sensor node that wakes once per second, runs 20 ms at 40 mA and sleeps at 20 µA averages (40 mA × 0.020 s + 0.020 mA × 0.980 s) / 1 s = 0.82 mA. Compare this with the energy to send the raw data by radio before deciding where to run the model.

### 11.4 Accuracy on the device

- Feed the device a fixed set of test feature arrays (from flash or over UART), collect its outputs, and compare them with the host int8 interpreter. With reference kernels or CMSIS-NN (bit-exact with the TFLite reference) the outputs should match exactly; with other optimised kernels expect small differences and check that the class decisions match.
- Then test end to end: play recorded audio through a speaker at a fixed distance, or mount the board on the real machine, and count hits, misses and false alarms.

## 12. Update the model in the field

| Approach | How | Use when |
|---|---|---|
| Model inside the application image | The C array is compiled in; a normal firmware OTA updates firmware and model together | Default. The op resolver, feature code and model always match. A/B slots and rollback come from the platform (`webui-and-ota.md`, production rule 10 in `SKILL.md`). |
| Model in its own flash partition | Two data partitions (model A and B); the firmware maps the active one and reads the model in place | Models change more often than firmware, or downloads must be small |

Rules for a separate model partition (common practice):

- Prefix the model with a header: magic, header version, model ID and version, the firmware ABI it needs (feature definition version, op resolver version), input and output shapes and quantization parameters, model length, CRC-32 or SHA-256, and a signature if the device verifies signatures.
- Download into the inactive slot, verify length, hash and signature, then run a self-test: a stored test input must give the stored output. Only then switch the active-slot record (written with the A/B record method in `embedded-firmware/references/persistence-and-power-fail.md`).
- Refuse a model whose required resolver or feature version the firmware does not have. Fall back to the previous slot after a failed self-test or a crash loop.
- Treat the model as untrusted input until it is authenticated: the interpreter assumes a well-formed FlatBuffer.
- On ESP-IDF, find the partition with `esp_partition_find_first(ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_ANY, "model_a")` and map it with `esp_partition_mmap(part, 0, part->size, ESP_PARTITION_MMAP_DATA, &ptr, &handle)` (ESP-IDF v6.1 API). The mapping rounds down to a 64 KB boundary internally; partitions start on 4 KB boundaries, so start the model at a header length that is a multiple of 16 bytes to keep it aligned.

## 13. Worked example: keyword spotting on ESP32-S3

Goal: detect two or ten spoken commands on an ESP32-S3 module (dual-core Xtensa LX7 at 240 MHz, 512 KB SRAM, optional PSRAM; see `microcontrollers/references/esp-family.md`) with an I2S MEMS microphone.

### 13.1 Choose the path

- Fixed wake words in Espressif's list: ESP-SR WakeNet is already trained and tuned. WakeNet9 (2 channels, quantised) on ESP32-S3 uses 16 KB RAM and 324 KB PSRAM and takes 3.0 ms per 32 ms audio frame; Espressif reports 94 to 98 % detection at 1 m and 3 m and one false trigger in 12 hours for the "Alexa" model (ESP-SR benchmark page).
- Your own words: train a micro_speech-style or DS-CNN model and run it with esp-tflite-micro and ESP-NN. The rest of this example takes that path.

### 13.2 Budget (sourced and computed numbers)

| Item | Value | Source |
|---|---|---|
| Audio format | 16 kHz, 16-bit, mono | micro_speech README |
| Frame and stride | 30 ms (480 samples), 20 ms (320 samples) | micro_speech README |
| Frames per 1 s window | 49 | computed (section 5.1) |
| Input tensor, micro_speech | 49 × 40 int8 = 1960 bytes | computed from README shape |
| Input tensor, DS-CNN | 49 × 10 MFCC = 490 values | MLPerf Tiny |
| Model flash, micro_speech | under 20 kB | micro_speech README |
| Model flash, DS-CNN | 52.5 KB (38.6 k parameters) | MLPerf Tiny paper |
| Audio ring buffer, 1 s | 16 000 × 2 bytes = 32 000 bytes | computed |
| Tensor arena | measure (the upstream micro_speech test reserves 28 584 bytes for one Xtensa build) | tflite-micro test source |
| Front-end deadline | one stride processed every 20 ms | computed |
| Reference latency | person detection (a much larger CNN) 54 ms with ESP-NN at 240 MHz | ESP-NN README |

CPU load (formula with placeholder numbers to replace by measurements): load = (t_frontend × 50 strides/s + t_inference × inferences/s) / 1 s. With 1 ms per frame and a 10 ms inference every 80 ms (12.5 per second): (50 × 1 ms + 12.5 × 10 ms) / 1000 ms = 17.5 % of one core.

### 13.3 Steps

1. Record each word from many speakers and distances, plus "unknown" speech and room noise, with the logger firmware (section 3); split by speaker.
2. Build features with the tflite-micro audio front end, or CMSIS-DSP / ESP-DSP code with tables shared with the training script, and compare device and host features on ten files.
3. Train, quantize with about 300 representative clips (section 9), and check int8 accuracy on the test speakers.
4. Convert with `tflite_to_c_array.py --max-bytes <flash budget>`, register the model's operators and measure the arena (section 10).
5. Run capture on one core at high priority and features plus inference on the other, below the control task; post results to a queue.
6. Measure `Invoke()` time, front-end time, CPU load, false rejects on the test set, false accepts per hour on background audio, and supply current; print the model ID in the boot banner.

## 14. Worked example sketch: vibration anomaly detection

Goal: flag abnormal vibration on a pump or fan with an accelerometer bolted to the housing, trained only on normal running.

- Features (example choices): windows of 256 samples with 50 % overlap; FFT magnitude; 32 log band energies; normalisation constants from the training set.
- Model: dense autoencoder 32 → 16 → 8 → 16 → 32. Parameter count (computed): (32 × 16 + 16) + (16 × 8 + 8) + (8 × 16 + 16) + (16 × 32 + 32) = 1352, about 1.4 KB of int8 weights.
- Score: mean squared reconstruction error per window, averaged over several windows. Threshold: a high percentile (for example the 99th) of scores on held-out normal data (common practice); tune with the false-alarm rate the customer accepts.
- Baseline beside it: RMS velocity or acceleration against limits. Alert on either, log both.
- Drift: record scores in the field; retrain with new normal data after maintenance or a mounting change, and version the threshold with the model.
- For a reference with published numbers, see the MLPerf Tiny anomaly detection benchmark (FC autoencoder, 640 inputs, 270 KB, AUC 0.86 int8).

## 15. Corrections to common advice

- "TensorFlow Lite Micro is deprecated." It was renamed in the documentation (LiteRT for Microcontrollers); the repository, API and `.tflite` format are the same.
- "Use microTVM to compile models for bare metal." The TVM project phased the micro flow out; it remains only in TVM 0.18.0 and earlier, unmaintained.
- "Use X-CUBE-AI for STM32." ST marks X-CUBE-AI NRND and points to STM32Cube AI Studio built on ST Edge AI Core.
- "`xxd -i` output is ready to use." It is neither `const` nor aligned; a non-const array is copied into RAM at startup.
- "The arena should be about the model size." The two are unrelated; measure with `arena_used_bytes()`.
- "uint8 quantization is the standard." LiteRT's current specification uses int8 with symmetric per-channel weights.
- "98 % on the test set means it works in the field." Test sets cut from the training recordings leak; split by session, device or speaker, and measure false alarms per hour on long background recordings.

## Sources

- LiteRT for Microcontrollers overview (Google, updated 2026-05-28): https://developers.google.com/edge/litert/microcontrollers/overview — name, 16 KB runtime, limitations, platforms.
- LiteRT "Build and convert models" for microcontrollers: https://developers.google.com/edge/litert/microcontrollers/build_convert — `xxd -i`, `const`, op support, model size advice.
- "TensorFlow Lite is now LiteRT" (Google Developers Blog, 4 Sep 2024): https://developers.googleblog.com/en/tensorflow-lite-is-now-litert/ — rename, unchanged `.tflite` format.
- LiteRT post-training quantization: https://developers.google.com/edge/litert/conversion/tensorflow/quantization/post_training_quantization — converter settings, 100 to 500 samples, benefits table, 16x8 mode.
- LiteRT 8-bit quantization specification: https://developers.google.com/edge/litert/conversion/tensorflow/quantization/quantization_spec — formula, per-axis weights, activation range, bias.
- tflite-micro repository: https://github.com/tensorflow/tflite-micro — status, no tagged releases, platforms.
- `micro_interpreter.h`: https://github.com/tensorflow/tflite-micro/blob/main/tensorflow/lite/micro/micro_interpreter.h — constructor, `AllocateTensors()`, `arena_used_bytes()` and its 16-byte note.
- micro_speech README and test: https://github.com/tensorflow/tflite-micro/blob/main/tensorflow/lite/micro/examples/micro_speech/README.md and .../micro_speech_test.cc — audio format, framing, front-end stages, model size, resolver sizes, arena constant.
- TFLM memory management: https://github.com/tensorflow/tflite-micro/blob/main/tensorflow/lite/micro/docs/memory_management.md — arena sections, `RecordingMicroInterpreter`.
- `generate_cc_arrays.py`: https://github.com/tensorflow/tflite-micro/blob/main/tensorflow/lite/micro/tools/generate_cc_arrays.py — `alignas(16)` model arrays.
- `micro_profiler.h`: https://github.com/tensorflow/tflite-micro/blob/main/tensorflow/lite/micro/micro_profiler.h — profiler methods, 4096 events.
- gen_micro_mutable_op_resolver README: https://github.com/tensorflow/tflite-micro/blob/main/tensorflow/lite/micro/tools/gen_micro_mutable_op_resolver/README.md — resolver generation.
- esp-tflite-micro: https://github.com/espressif/esp-tflite-micro — component, IDF versions, examples, benchmark table.
- ESP-NN: https://github.com/espressif/esp-nn — optimised ops, chip support, person detection and MobileNetV3 timings, PSRAM vs internal arena.
- ESP-DL: https://github.com/espressif/esp-dl — version news, `.espdl`, ESP-PPQ, ONNX path, IDF requirement.
- ESP-SR benchmark (ESP32-S3): https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/benchmark/README.html — WakeNet memory, time per frame, accuracy, false triggers.
- ESP-IDF v6.1 partition API (ESP32-S3): https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/storage/partition.html — `esp_partition_find_first`, `esp_partition_mmap`.
- CMSIS-NN: https://github.com/ARM-software/CMSIS-NN — operators, cores, bit-exactness, release cadence.
- CMSIS-DSP MFCC F32: https://arm-software.github.io/CMSIS-DSP/latest/group__MFCCF32.html — MFCC API and table generation.
- ST X-CUBE-AI product page: https://www.st.com/en/embedded-software/x-cube-ai.html — NRND status, replacement part.
- ST STEDGEAI-CUBEAI (STM32Cube AI Studio): https://www.st.com/en/development-tools/stedgeai-cubeai.html — replacement for X-CUBE-AI, inputs, NPU support.
- ST Edge AI Core product page and documentation: https://www.st.com/en/development-tools/stedgeai-core.html, https://stedgeai-dc.st.com/assets/embedded-docs/index.html and .../command_line_interface.html — targets, version 4.0.0, `stedgeai` commands.
- Edge Impulse acquisition post (10 Mar 2025): https://www.edgeimpulse.com/blog/edge-impulse-qualcomm-acquisition/ — acquisition, continued multi-vendor support.
- Edge Impulse FAQ: https://www.edgeimpulse.com/faqs — free plan, deployment formats.
- Edge Impulse EON compiler: https://docs.edgeimpulse.com/docs/edge-impulse-studio/deployment/eon-compiler — RAM / flash claims, supported model types.
- Apache TVM forum, "Phasing out Legacy Components" (Nov 2024): https://discuss.tvm.apache.org/t/phasing-out-legacy-components/17703 and "Is microTVM still supported" (Aug 2024): https://discuss.tvm.apache.org/t/is-microtvm-still-supported/17563 — microTVM status.
- Arm Vela on PyPI: https://pypi.org/project/ethos-u-vela/ — version 5.2.0, supported NPUs, output format.
- Arm Ethos-U85 and U55 product pages: https://www.arm.com/products/silicon-ip-cpu/ethos/ethos-u85 and https://www.arm.com/products/silicon-ip-cpu/ethos/ethos-u55 — MAC range, TOPS, host CPUs.
- ExecuTorch Arm Ethos-U backend: https://docs.pytorch.org/executorch/stable/backends/arm-ethos-u/arm-ethos-u-overview.html — PyTorch path to Ethos-U.
- ST STM32N6 series: https://www.st.com/en/microcontrollers-microprocessors/stm32n6-series.html — CPU, Neural-ART NPU, RAM.
- Alif Ensemble family: https://alifsemi.com/products/ensemble/ — cores, Ethos-U55, memory.
- NXP MCX N series: https://www.nxp.com/products/processors-and-microcontrollers/arm-microcontrollers/general-purpose-mcus/mcx-arm-cortex-m/mcx-n-series-microcontrollers:MCX-N-SERIES — cores, eIQ Neutron NPU, SRAM.
- Renesas RA8P1: https://www.renesas.com/en/products/ra8p1 — cores, Ethos-U55 GOPS, SRAM.
- MLPerf Tiny Benchmark paper (Banbury et al., arXiv 2106.07597): https://arxiv.org/pdf/2106.07597 — DS-CNN and autoencoder sizes, accuracy, features.
- MLPerf Tiny keyword spotting training README: https://github.com/mlcommons/tiny/blob/master/benchmark/training/keyword_spotting/README.md — 49 × 10 MFCC input, 12 classes.
