"""مولّد تلقائياً — مكتبة ft4222 لـ APL.

مكتبة ft4222 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ft4222، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FT4222_FUNCS = {
    "فت_4222_GPIO_اوتبوت": "ft4222.GPIO.Output",
    "فت_4222_GPIO_بورت": "ft4222.GPIO.Port",
    "فت_4222_GPIO_تريجير": "ft4222.GPIO.Trigger",
    "فت_4222_GPIO_دير": "ft4222.GPIO.Dir",
    "فت_4222_I_2_C_ماستير_علم": "ft4222.I2CMaster.Flag",
    "فت_4222_I_2_C_ماستير_كونترولير_ستاتوس": "ft4222.I2CMaster.ControllerStatus",
    "فت_4222_SPI_دريفينج_سترينجث": "ft4222.SPI.DrivingStrength",
    "فت_4222_SPI_سلاف_بروتوكول": "ft4222.SPISlave.Protocol",
    "فت_4222_SPI_كبول": "ft4222.SPI.Cpol",
    "فت_4222_SPI_كفا": "ft4222.SPI.Cpha",
    "فت_4222_SPI_ماستير_سلاف_سيليكت": "ft4222.SPIMaster.SlaveSelect",
    "فت_4222_SPI_ماستير_كلوك": "ft4222.SPIMaster.Clock",
    "فت_4222_SPI_ماستير_نمط": "ft4222.SPIMaster.Mode",
    "فت_4222_فت_4222_FT_2_XX_ديفيك_خطأ": "ft4222.ft4222.FT2XXDeviceError",
    "فت_4222_فت_4222_FT_4222_ديفيك_خطأ": "ft4222.ft4222.FT4222DeviceError",
    "فت_4222_فت_4222_بورج": "ft4222.ft4222.Purge",
    "فت_4222_فت_4222_سيس_كلوك": "ft4222.ft4222.SysClock",
    "فت_4222_فت_4222_فت42": "ft4222.ft4222.FT4222",
    "فت_4222_فت_4222_فت42_أغلق": "ft4222.ft4222.FT4222.close",
    "فت_4222_فت_4222_فت42_بورج": "ft4222.ft4222.FT4222.purge",
    "فت_4222_فت_4222_فت42_تشيب_ريسيت": "ft4222.ft4222.FT4222.chipReset",
    "فت_4222_فت_4222_فت42_جبيو_اقرأ": "ft4222.ft4222.FT4222.gpio_Read",
    "فت_4222_فت_4222_فت42_جبيو_اقرأ_تريجير_كويوي": "ft4222.ft4222.FT4222.gpio_ReadTriggerQueue",
    "فت_4222_فت_4222_فت42_جبيو_اكتب": "ft4222.ft4222.FT4222.gpio_Write",
    "فت_4222_فت_4222_فت42_جبيو_انتظار": "ft4222.ft4222.FT4222.gpio_Wait",
    "فت_4222_فت_4222_فت42_جبيو_جلب_تريجير_ستاتوس": "ft4222.ft4222.FT4222.gpio_GetTriggerStatus",
    "فت_4222_فت_4222_فت42_جبيو_ضبط_ينبوت_تريجير": "ft4222.ft4222.FT4222.gpio_SetInputTrigger",
    "فت_4222_فت_4222_فت42_جبيو_ينيت": "ft4222.ft4222.FT4222.gpio_Init",
    "فت_4222_فت_4222_فت42_جلب_أقصى_ترانسفير_حجم": "ft4222.ft4222.FT4222.getMaxTransferSize",
    "فت_4222_فت_4222_فت42_جلب_تشيب_نمط": "ft4222.ft4222.FT4222.getChipMode",
    "فت_4222_فت_4222_فت42_جلب_كلوك": "ft4222.ft4222.FT4222.getClock",
    "فت_4222_فت_4222_فت42_جلب_لاتينسي_تيمير": "ft4222.ft4222.FT4222.getLatencyTimer",
    "فت_4222_فت_4222_فت42_دورة_بورت": "ft4222.ft4222.FT4222.cyclePort",
    "فت_4222_فت_4222_فت42_ريسيت_بورت": "ft4222.ft4222.FT4222.resetPort",
    "فت_4222_فت_4222_فت42_ريسيت_ديفيك": "ft4222.ft4222.FT4222.resetDevice",
    "فت_4222_فت_4222_فت42_سبي_ريسيت": "ft4222.ft4222.FT4222.spi_Reset",
    "فت_4222_فت_4222_فت42_سبي_ريسيت_ترانساكتيون": "ft4222.ft4222.FT4222.spi_ResetTransaction",
    "فت_4222_فت_4222_فت42_سبي_سلاف_اقرأ": "ft4222.ft4222.FT4222.spiSlave_Read",
    "فت_4222_فت_4222_فت42_سبي_سلاف_اكتب": "ft4222.ft4222.FT4222.spiSlave_Write",
    "فت_4222_فت_4222_فت42_سبي_سلاف_جلب_ركس_ستاتوس": "ft4222.ft4222.FT4222.spiSlave_GetRxStatus",
    "فت_4222_فت_4222_فت42_سبي_سلاف_ضبط_نمط": "ft4222.ft4222.FT4222.spiSlave_SetMode",
    "فت_4222_فت_4222_فت42_سبي_سلاف_ينيت": "ft4222.ft4222.FT4222.spiSlave_Init",
    "فت_4222_فت_4222_فت42_سبي_سلاف_ينيت_يكس": "ft4222.ft4222.FT4222.spiSlave_InitEx",
    "فت_4222_فت_4222_فت42_سبي_ضبط_دريفينج_سترينجث": "ft4222.ft4222.FT4222.spi_SetDrivingStrength",
    "فت_4222_فت_4222_فت42_سبي_ماستير_سينجل_اقرأ": "ft4222.ft4222.FT4222.spiMaster_SingleRead",
    "فت_4222_فت_4222_فت42_سبي_ماستير_سينجل_اقرأ_اكتب": "ft4222.ft4222.FT4222.spiMaster_SingleReadWrite",
    "فت_4222_فت_4222_فت42_سبي_ماستير_سينجل_اكتب": "ft4222.ft4222.FT4222.spiMaster_SingleWrite",
    "فت_4222_فت_4222_فت42_سبي_ماستير_ضبط_أسطر": "ft4222.ft4222.FT4222.spiMaster_SetLines",
    "فت_4222_فت_4222_فت42_سبي_ماستير_مولتي_اقرأ_اكتب": "ft4222.ft4222.FT4222.spiMaster_MultiReadWrite",
    "فت_4222_فت_4222_فت42_سبي_ماستير_نهاية_ترانساكتيون": "ft4222.ft4222.FT4222.spiMaster_EndTransaction",
    "فت_4222_فت_4222_فت42_سبي_ماستير_ينيت": "ft4222.ft4222.FT4222.spiMaster_Init",
    "فت_4222_فت_4222_فت42_ضبط_USB_باراميتيرس": "ft4222.ft4222.FT4222.setUSBParameters",
    "فت_4222_فت_4222_فت42_ضبط_تيمياوتس": "ft4222.ft4222.FT4222.setTimeouts",
    "فت_4222_فت_4222_فت42_ضبط_سوسبيند_اوت": "ft4222.ft4222.FT4222.setSuspendOut",
    "فت_4222_فت_4222_فت42_ضبط_كلوك": "ft4222.ft4222.FT4222.setClock",
    "فت_4222_فت_4222_فت42_ضبط_لاتينسي_تيمير": "ft4222.ft4222.FT4222.setLatencyTimer",
    "فت_4222_فت_4222_فت42_ضبط_واك_وب_ينتيروبت": "ft4222.ft4222.FT4222.setWakeUpInterrupt",
    "فت_4222_فت_4222_فت42_فيندور_كمد_جلب": "ft4222.ft4222.FT4222.vendorCmdGet",
    "فت_4222_فت_4222_فت42_فيندور_كمد_ضبط": "ft4222.ft4222.FT4222.vendorCmdSet",
    "فت_4222_فت_4222_فت42_ي_2_ك_سلاف_اقرأ": "ft4222.ft4222.FT4222.i2cSlave_Read",
    "فت_4222_فت_4222_فت42_ي_2_ك_سلاف_اكتب": "ft4222.ft4222.FT4222.i2cSlave_Write",
    "فت_4222_فت_4222_فت42_ي_2_ك_سلاف_جلب_ادريس": "ft4222.ft4222.FT4222.i2cSlave_GetAddress",
    "فت_4222_فت_4222_فت42_ي_2_ك_سلاف_جلب_ركس_ستاتوس": "ft4222.ft4222.FT4222.i2cSlave_GetRxStatus",
    "فت_4222_فت_4222_فت42_ي_2_ك_سلاف_ريسيت": "ft4222.ft4222.FT4222.i2cSlave_Reset",
    "فت_4222_فت_4222_فت42_ي_2_ك_سلاف_ضبط_ادريس": "ft4222.ft4222.FT4222.i2cSlave_SetAddress",
    "فت_4222_فت_4222_فت42_ي_2_ك_سلاف_ضبط_ريسب_كلمة": "ft4222.ft4222.FT4222.i2cSlave_SetRespWord",
    "فت_4222_فت_4222_فت42_ي_2_ك_سلاف_ضبط_كلوك_ستريتش": "ft4222.ft4222.FT4222.i2cSlave_SetClockStretch",
    "فت_4222_فت_4222_فت42_ي_2_ك_سلاف_ينيت": "ft4222.ft4222.FT4222.i2cSlave_Init",
    "فت_4222_فت_4222_فت42_ي_2_ك_ماستير_اقرأ": "ft4222.ft4222.FT4222.i2cMaster_Read",
    "فت_4222_فت_4222_فت42_ي_2_ك_ماستير_اقرأ_يكس": "ft4222.ft4222.FT4222.i2cMaster_ReadEx",
    "فت_4222_فت_4222_فت42_ي_2_ك_ماستير_اكتب": "ft4222.ft4222.FT4222.i2cMaster_Write",
    "فت_4222_فت_4222_فت42_ي_2_ك_ماستير_اكتب_يكس": "ft4222.ft4222.FT4222.i2cMaster_WriteEx",
    "فت_4222_فت_4222_فت42_ي_2_ك_ماستير_جلب_ستاتوس": "ft4222.ft4222.FT4222.i2cMaster_GetStatus",
    "فت_4222_فت_4222_فت42_ي_2_ك_ماستير_ريسيت": "ft4222.ft4222.FT4222.i2cMaster_Reset",
    "فت_4222_فت_4222_فت42_ي_2_ك_ماستير_ينيت": "ft4222.ft4222.FT4222.i2cMaster_Init",
}

FT4222_CONSTS = {
    "فت_4222_GPIO_اوتبوت_HIGH": "ft4222.GPIO.Output.HIGH",
    "فت_4222_GPIO_اوتبوت_LOW": "ft4222.GPIO.Output.LOW",
    "فت_4222_GPIO_بورت_P0": "ft4222.GPIO.Port.P0",
    "فت_4222_GPIO_بورت_P1": "ft4222.GPIO.Port.P1",
    "فت_4222_GPIO_بورت_P2": "ft4222.GPIO.Port.P2",
    "فت_4222_GPIO_بورت_P3": "ft4222.GPIO.Port.P3",
    "فت_4222_GPIO_تريجير_LEVEL_HIGH": "ft4222.GPIO.Trigger.LEVEL_HIGH",
    "فت_4222_GPIO_تريجير_LEVEL_LOW": "ft4222.GPIO.Trigger.LEVEL_LOW",
    "فت_4222_GPIO_تريجير_ريسينج": "ft4222.GPIO.Trigger.RISING",
    "فت_4222_GPIO_تريجير_فالينج": "ft4222.GPIO.Trigger.FALLING",
    "فت_4222_GPIO_دير_INPUT": "ft4222.GPIO.Dir.INPUT",
    "فت_4222_GPIO_دير_اوتبوت": "ft4222.GPIO.Dir.OUTPUT",
    "فت_4222_I_2_C_ماستير_علم_NONE": "ft4222.I2CMaster.Flag.NONE",
    "فت_4222_I_2_C_ماستير_علم_START": "ft4222.I2CMaster.Flag.START",
    "فت_4222_I_2_C_ماستير_علم_START_AND_STOP": "ft4222.I2CMaster.Flag.START_AND_STOP",
    "فت_4222_I_2_C_ماستير_علم_STOP": "ft4222.I2CMaster.Flag.STOP",
    "فت_4222_I_2_C_ماستير_علم_ريبيتيد_START": "ft4222.I2CMaster.Flag.REPEATED_START",
    "فت_4222_I_2_C_ماستير_كونترولير_ستاتوس_ARB_LOST": "ft4222.I2CMaster.ControllerStatus.ARB_LOST",
    "فت_4222_I_2_C_ماستير_كونترولير_ستاتوس_BUSY": "ft4222.I2CMaster.ControllerStatus.BUSY",
    "فت_4222_I_2_C_ماستير_كونترولير_ستاتوس_BUS_BUSY": "ft4222.I2CMaster.ControllerStatus.BUS_BUSY",
    "فت_4222_I_2_C_ماستير_كونترولير_ستاتوس_DATA_NACK": "ft4222.I2CMaster.ControllerStatus.DATA_NACK",
    "فت_4222_I_2_C_ماستير_كونترولير_ستاتوس_ERROR": "ft4222.I2CMaster.ControllerStatus.ERROR",
    "فت_4222_I_2_C_ماستير_كونترولير_ستاتوس_IDLE": "ft4222.I2CMaster.ControllerStatus.IDLE",
    "فت_4222_I_2_C_ماستير_كونترولير_ستاتوس_ادريس_NACK": "ft4222.I2CMaster.ControllerStatus.ADDRESS_NACK",
    "فت_4222_SPI_دريفينج_سترينجث_DS4MA": "ft4222.SPI.DrivingStrength.DS4MA",
    "فت_4222_SPI_دريفينج_سترينجث_DS8MA": "ft4222.SPI.DrivingStrength.DS8MA",
    "فت_4222_SPI_دريفينج_سترينجث_دس12ما": "ft4222.SPI.DrivingStrength.DS12MA",
    "فت_4222_SPI_دريفينج_سترينجث_دس16ما": "ft4222.SPI.DrivingStrength.DS16MA",
    "فت_4222_SPI_سلاف_بروتوكول_SPI_SLAVE_NO_ACK": "ft4222.SPISlave.Protocol.SPI_SLAVE_NO_ACK",
    "فت_4222_SPI_سلاف_بروتوكول_SPI_SLAVE_NO_بروتوكول": "ft4222.SPISlave.Protocol.SPI_SLAVE_NO_PROTOCOL",
    "فت_4222_SPI_سلاف_بروتوكول_SPI_SLAVE_WITH_بروتوكول": "ft4222.SPISlave.Protocol.SPI_SLAVE_WITH_PROTOCOL",
    "فت_4222_SPI_كبول_IDLE_HIGH": "ft4222.SPI.Cpol.IDLE_HIGH",
    "فت_4222_SPI_كبول_IDLE_LOW": "ft4222.SPI.Cpol.IDLE_LOW",
    "فت_4222_SPI_كفا_CLK_تريلينج": "ft4222.SPI.Cpha.CLK_TRAILING",
    "فت_4222_SPI_كفا_CLK_ليدينج": "ft4222.SPI.Cpha.CLK_LEADING",
    "فت_4222_SPI_ماستير_سلاف_سيليكت_SS0": "ft4222.SPIMaster.SlaveSelect.SS0",
    "فت_4222_SPI_ماستير_سلاف_سيليكت_SS1": "ft4222.SPIMaster.SlaveSelect.SS1",
    "فت_4222_SPI_ماستير_سلاف_سيليكت_SS2": "ft4222.SPIMaster.SlaveSelect.SS2",
    "فت_4222_SPI_ماستير_سلاف_سيليكت_SS3": "ft4222.SPIMaster.SlaveSelect.SS3",
    "فت_4222_SPI_ماستير_كلوك_DIV_128": "ft4222.SPIMaster.Clock.DIV_128",
    "فت_4222_SPI_ماستير_كلوك_DIV_16": "ft4222.SPIMaster.Clock.DIV_16",
    "فت_4222_SPI_ماستير_كلوك_DIV_2": "ft4222.SPIMaster.Clock.DIV_2",
    "فت_4222_SPI_ماستير_كلوك_DIV_256": "ft4222.SPIMaster.Clock.DIV_256",
    "فت_4222_SPI_ماستير_كلوك_DIV_32": "ft4222.SPIMaster.Clock.DIV_32",
    "فت_4222_SPI_ماستير_كلوك_DIV_4": "ft4222.SPIMaster.Clock.DIV_4",
    "فت_4222_SPI_ماستير_كلوك_DIV_512": "ft4222.SPIMaster.Clock.DIV_512",
    "فت_4222_SPI_ماستير_كلوك_DIV_64": "ft4222.SPIMaster.Clock.DIV_64",
    "فت_4222_SPI_ماستير_كلوك_DIV_8": "ft4222.SPIMaster.Clock.DIV_8",
    "فت_4222_SPI_ماستير_كلوك_NONE": "ft4222.SPIMaster.Clock.NONE",
    "فت_4222_SPI_ماستير_نمط_DUAL": "ft4222.SPIMaster.Mode.DUAL",
    "فت_4222_SPI_ماستير_نمط_NONE": "ft4222.SPIMaster.Mode.NONE",
    "فت_4222_SPI_ماستير_نمط_QUAD": "ft4222.SPIMaster.Mode.QUAD",
    "فت_4222_SPI_ماستير_نمط_سينجل": "ft4222.SPIMaster.Mode.SINGLE",
    "فت_4222_فت_4222_بورج_RX": "ft4222.ft4222.Purge.RX",
    "فت_4222_فت_4222_بورج_TX": "ft4222.ft4222.Purge.TX",
    "فت_4222_فت_4222_سيس_كلوك_CLK_24": "ft4222.ft4222.SysClock.CLK_24",
    "فت_4222_فت_4222_سيس_كلوك_CLK_48": "ft4222.ft4222.SysClock.CLK_48",
    "فت_4222_فت_4222_سيس_كلوك_CLK_60": "ft4222.ft4222.SysClock.CLK_60",
    "فت_4222_فت_4222_سيس_كلوك_CLK_80": "ft4222.ft4222.SysClock.CLK_80",
}

IMPORT_MODULES = ['ft4222', 'ft4222.GPIO', 'ft4222.I2CMaster', 'ft4222.SPI', 'ft4222.SPIMaster', 'ft4222.SPISlave', 'ft4222.ft4222']
IMPORT_CHECK = r"(?<![\w.])(?:ft4222)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FT4222_HELP = [
    "# ft4222 - مكتبة ft4222 للغة APL",
]

_FT4222_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ft4222_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FT4222_CONSTS:
        return FT4222_CONSTS[word]
    if word in FT4222_FUNCS:
        return FT4222_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FT4222_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FT4222_TOKEN.sub(_ft4222_replace, text)
