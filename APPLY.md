# Применение THR FIFO-патча (QIDI Q2 System 1.1.1, KLP_MCU_THR_V1.0.5)

В репозитории лежат стоковый `QD_Q2_THR` (`e114de22…c8f8b`) и патченый
`QD_Q2_THR_1.0.5_TLTG_FIFO_v1.bin` (`55e37585…9814`). Не применять к другой
версии THR; во время прошивки не выключать принтер, печать не должна идти.

Все команды ниже выполняются **на принтере** после входа по SSH:

```bash
ssh mks@<printer-ip>
```

## 1. Проверка перед прошивкой (read-only)

```bash
systemctl is-active klipper moonraker
curl -s http://127.0.0.1:7125/printer/info
grep -m1 "Loaded MCU .THR." /home/mks/printer_data/logs/klippy.log
```

Ожидаемо: `active` ×2, `state: ready`, `KLP_MCU_THR_V1.0.5` (или `V2_1.0.5`). Иначе — стоп.

## 2. Клонирование репозитория и прошивка

```bash
cd
git clone https://github.com/choolkov/qidi-q2-1.1.1-THR-FIFO-patch.git
cd qidi-q2-1.1.1-THR-FIFO-patch
sha256sum QD_Q2_THR_1.0.5_TLTG_FIFO_v1.bin

sudo systemctl stop klipper
sudo /home/mks/mcu_update_THR.sh ./QD_Q2_THR_1.0.5_TLTG_FIFO_v1.bin
sudo systemctl start klipper
```

Хэш бинарника должен быть `55e37585…9814`; после прошивки ждём `> Done!`,
`> Finish`, код возврата 0.

## 3. Чеклист после прошивки

```bash
systemctl is-active klipper moonraker
curl -s http://127.0.0.1:7125/printer/info
grep -cE "Timer too close|Shutdown" /home/mks/printer_data/logs/klippy.log
python3 tools/check_thr_rate.py
```

Ожидаемо: `active` ×2, `ready`, `0` ошибок, ~1596 отсчётов/с, 0 пропусков.
**Обязательно переснять Input shaper** (`M901`).

## 4. Откат

```bash
cd qidi-q2-1.1.1-THR-FIFO-patch
sudo systemctl stop klipper
sudo /home/mks/mcu_update_THR.sh ./QD_Q2_THR
sudo systemctl start klipper
```

После отката: `klippy_state=ready`, частота LIS2DW ~391 отсчёт/с.

## 5. Сборка патча из стока (по желанию)

```bash
python3 tools/patch_thr.py --dry-run
python3 tools/patch_thr.py
```

Точки патча: `patches/q2-thr-lis2dw-fifo-v1.json`, `patches/q2-thr-lis2dw-fifo-v1.patch`.
