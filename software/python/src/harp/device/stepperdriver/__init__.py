# This file was automatically generated and should not be edited directly.
# To make changes, edit the device metadata and regenerate the interface.

import enum
from typing import Any, ClassVar

import numpy as np
from harp.protocol import (
    AnonymousPayload,
    BitMask,
    Field,
    GroupMask,
    IdentityConverter,
    PayloadType,
    RegisterBase,
    RegisterFloat,
    RegisterS16,
    RegisterS32,
    RegisterU16,
    RegisterU8,
    StructPayload,
)
from harp.device.core import REGISTER_MAP as _CORE_REGISTER_MAP


__all__ = [
    "DEVICE_NAME",
    "WHO_AM_I",
    "StepperMotors",
    "QuadratureEncoders",
    "DigitalInputs",
    "DigitalInputStates",
    "EncoderModeConfig",
    "EncoderSamplingRateConfig",
    "MotorOperationMode",
    "MicrostepResolution",
    "HoldCurrentReduction",
    "InputOpModeConfig",
    "TriggerConfig",
    "InterlockEnabledConfig",
    "AccumulatedStepsSamplingRateConfig",
    "DeviceStateMode",
    "EnableDriverPayload",
    "DisableDriverPayload",
    "EnableEncodersPayload",
    "DisableEncodersPayload",
    "EnableDigitalInputsPayload",
    "DisableDigitalInputsPayload",
    "Motor0OperationModePayload",
    "Motor1OperationModePayload",
    "Motor2OperationModePayload",
    "Motor3OperationModePayload",
    "Motor0MicrostepResolutionPayload",
    "Motor1MicrostepResolutionPayload",
    "Motor2MicrostepResolutionPayload",
    "Motor3MicrostepResolutionPayload",
    "Motor0MaximumRunCurrentPayload",
    "Motor1MaximumRunCurrentPayload",
    "Motor2MaximumRunCurrentPayload",
    "Motor3MaximumRunCurrentPayload",
    "Motor0HoldCurrentReductionPayload",
    "Motor1HoldCurrentReductionPayload",
    "Motor2HoldCurrentReductionPayload",
    "Motor3HoldCurrentReductionPayload",
    "Motor0StepIntervalPayload",
    "Motor1StepIntervalPayload",
    "Motor2StepIntervalPayload",
    "Motor3StepIntervalPayload",
    "Motor0MaximumStepIntervalPayload",
    "Motor1MaximumStepIntervalPayload",
    "Motor2MaximumStepIntervalPayload",
    "Motor3MaximumStepIntervalPayload",
    "Motor0StepAccelerationIntervalPayload",
    "Motor1StepAccelerationIntervalPayload",
    "Motor2StepAccelerationIntervalPayload",
    "Motor3StepAccelerationIntervalPayload",
    "EncoderModePayload",
    "EncoderSamplingRatePayload",
    "Input0OpModePayload",
    "Input1OpModePayload",
    "Input2OpModePayload",
    "Input3OpModePayload",
    "InterlockEnabledPayload",
    "AccumulatedStepsSamplingRatePayload",
    "MotorStoppedPayload",
    "MotorOverVoltageDetectionPayload",
    "MotorRaisedErrorPayload",
    "EncodersPayload",
    "DigitalInputStatePayload",
    "DeviceStatePayload",
    "MoveRelativePayload",
    "MoveAbsolutePayload",
    "AccumulatedStepsPayload",
    "MaxPositionPayload",
    "MinPositionPayload",
    "StepRelativePayload",
    "StopMotorsPayload",
    "ResetEncodersPayload",
    "TriggerQuickMovementPayload",
    "EnableDriver",
    "DisableDriver",
    "EnableEncoders",
    "DisableEncoders",
    "EnableDigitalInputs",
    "DisableDigitalInputs",
    "Motor0OperationMode",
    "Motor1OperationMode",
    "Motor2OperationMode",
    "Motor3OperationMode",
    "Motor0MicrostepResolution",
    "Motor1MicrostepResolution",
    "Motor2MicrostepResolution",
    "Motor3MicrostepResolution",
    "Motor0MaximumRunCurrent",
    "Motor1MaximumRunCurrent",
    "Motor2MaximumRunCurrent",
    "Motor3MaximumRunCurrent",
    "Motor0HoldCurrentReduction",
    "Motor1HoldCurrentReduction",
    "Motor2HoldCurrentReduction",
    "Motor3HoldCurrentReduction",
    "Motor0StepInterval",
    "Motor1StepInterval",
    "Motor2StepInterval",
    "Motor3StepInterval",
    "Motor0MaximumStepInterval",
    "Motor1MaximumStepInterval",
    "Motor2MaximumStepInterval",
    "Motor3MaximumStepInterval",
    "Motor0StepAccelerationInterval",
    "Motor1StepAccelerationInterval",
    "Motor2StepAccelerationInterval",
    "Motor3StepAccelerationInterval",
    "EncoderMode",
    "EncoderSamplingRate",
    "Input0OpMode",
    "Input1OpMode",
    "Input2OpMode",
    "Input3OpMode",
    "InterlockEnabled",
    "AccumulatedStepsSamplingRate",
    "MotorStopped",
    "MotorOverVoltageDetection",
    "MotorRaisedError",
    "Encoders",
    "DigitalInputState",
    "DeviceState",
    "MoveRelative",
    "Motor0MoveRelative",
    "Motor1MoveRelative",
    "Motor2MoveRelative",
    "Motor3MoveRelative",
    "MoveAbsolute",
    "Motor0MoveAbsolute",
    "Motor1MoveAbsolute",
    "Motor2MoveAbsolute",
    "Motor3MoveAbsolute",
    "AccumulatedSteps",
    "Motor0AccumulatedSteps",
    "Motor1AccumulatedSteps",
    "Motor2AccumulatedSteps",
    "Motor3AccumulatedSteps",
    "MaxPosition",
    "Motor0MaxPosition",
    "Motor1MaxPosition",
    "Motor2MaxPosition",
    "Motor3MaxPosition",
    "MinPosition",
    "Motor0MinPosition",
    "Motor1MinPosition",
    "Motor2MinPosition",
    "Motor3MinPosition",
    "StepRelative",
    "Motor0StepRelative",
    "Motor1StepRelative",
    "Motor2StepRelative",
    "Motor3StepRelative",
    "StopMotors",
    "ResetEncoders",
    "TriggerQuickMovement",
    "Motor1QuickMovementPulseDistance",
    "Motor2QuickMovementPulseDistance",
    "Motor1QuickMovementNominalSpeed",
    "Motor2QuickMovementNominalSpeed",
    "Motor1QuickMovementInitialSpeed",
    "Motor2QuickMovementInitialSpeed",
    "Motor1QuickMovementAcceleration",
    "Motor2QuickMovementAcceleration",
    "Motor1QuickMovementDistance",
    "Motor2QuickMovementDistance",
    "REGISTER_MAP",
]

DEVICE_NAME: str = "StepperDriver"
WHO_AM_I: int = 1130


class StepperMotors(enum.IntFlag):
    """Specifies the index of each motor."""

    MOTOR0 = 0x1
    MOTOR1 = 0x2
    MOTOR2 = 0x4
    MOTOR3 = 0x8


class QuadratureEncoders(enum.IntFlag):
    """Specifies the index of each motor."""

    ENCODER0 = 0x1
    ENCODER1 = 0x2
    ENCODER2 = 0x4


class DigitalInputs(enum.IntFlag):
    """Specifies the available digital input lines."""

    INPUT0 = 0x1
    INPUT1 = 0x2
    INPUT2 = 0x4
    INPUT3 = 0x8


class DigitalInputStates(enum.IntFlag):
    """Specifies the state of the port and digital input line that changed."""

    INPUT0 = 0x1
    INPUT1 = 0x2
    INPUT2 = 0x4
    INPUT3 = 0x8
    INPUT0_CHANGED = 0x10
    INPUT1_CHANGED = 0x20
    INPUT2_CHANGED = 0x40
    INPUT3_CHANGED = 0x80


class EncoderModeConfig(enum.IntEnum):
    """Specifies the type of reading made from the quadrature QuadratureEncoders."""

    POSITION = 0
    DISPLACEMENT = 1


class EncoderSamplingRateConfig(enum.IntEnum):
    """Specifies the rate of the events from the quadrature QuadratureEncoders."""

    RATE100_HZ = 0
    RATE200_HZ = 1
    RATE250_HZ = 2
    RATE500_HZ = 3


class MotorOperationMode(enum.IntEnum):
    """Specifies the motor operation mode."""

    QUIET_MODE = 0
    DYNAMIC_MOVEMENTS = 1


class MicrostepResolution(enum.IntEnum):
    """Specifies the microstep resolution for each step pulse."""

    MICROSTEP8 = 0
    MICROSTEP16 = 1
    MICROSTEP32 = 2
    MICROSTEP64 = 3


class HoldCurrentReduction(enum.IntEnum):
    """Specifies the hold current reduction."""

    REDUCTION_TO50_PERCENT = 0
    REDUCTION_TO25_PERCENT = 1
    REDUCTION_TO12_PERCENT = 2
    NO_REDUCTION = 3


class InputOpModeConfig(enum.IntEnum):
    """Specifies the inputs operation mode."""

    EVENT_ONLY = 0
    STOP_MOTOR0_ON_RISING = 16
    STOP_MOTOR1_ON_RISING = 17
    STOP_MOTOR2_ON_RISING = 18
    STOP_MOTOR3_ON_RISING = 19
    STOP_MOTOR0_ON_FALLING = 32
    STOP_MOTOR1_ON_FALLING = 33
    STOP_MOTOR2_ON_FALLING = 34
    STOP_MOTOR3_ON_FALLING = 35


class TriggerConfig(enum.IntEnum):
    """Specifies the input trigger configuration."""

    FALLING_EDGE = 0
    RISING_EDGE = 1


class InterlockEnabledConfig(enum.IntEnum):
    """Specifies the external connector state that enables the device."""

    CLOSED = 0
    OPEN = 1


class AccumulatedStepsSamplingRateConfig(enum.IntEnum):
    """Specifies the rate of the accumulated steps events."""

    DISABLED = 0
    RATE10_HZ = 1
    RATE50_HZ = 2
    RATE100_HZ = 3


class DeviceStateMode(enum.IntEnum):
    """Specifies the current state of the device."""

    DISABLED = 0
    ENABLED = 1


class EnableDriverPayload(AnonymousPayload[np.uint8]):
    """Represents the EnableDriver payload."""

    __value__: StepperMotors = BitMask(enum=StepperMotors)


class DisableDriverPayload(AnonymousPayload[np.uint8]):
    """Represents the DisableDriver payload."""

    __value__: StepperMotors = BitMask(enum=StepperMotors)


class EnableEncodersPayload(AnonymousPayload[np.uint8]):
    """Represents the EnableEncoders payload."""

    __value__: QuadratureEncoders = BitMask(enum=QuadratureEncoders)


class DisableEncodersPayload(AnonymousPayload[np.uint8]):
    """Represents the DisableEncoders payload."""

    __value__: QuadratureEncoders = BitMask(enum=QuadratureEncoders)


class EnableDigitalInputsPayload(AnonymousPayload[np.uint8]):
    """Represents the EnableDigitalInputs payload."""

    __value__: DigitalInputs = BitMask(enum=DigitalInputs)


class DisableDigitalInputsPayload(AnonymousPayload[np.uint8]):
    """Represents the DisableDigitalInputs payload."""

    __value__: DigitalInputs = BitMask(enum=DigitalInputs)


class Motor0OperationModePayload(AnonymousPayload[np.uint8]):
    """Represents the Motor0OperationMode payload."""

    __value__: MotorOperationMode = GroupMask(enum=MotorOperationMode, mask=0xFF)


class Motor1OperationModePayload(AnonymousPayload[np.uint8]):
    """Represents the Motor1OperationMode payload."""

    __value__: MotorOperationMode = GroupMask(enum=MotorOperationMode, mask=0xFF)


class Motor2OperationModePayload(AnonymousPayload[np.uint8]):
    """Represents the Motor2OperationMode payload."""

    __value__: MotorOperationMode = GroupMask(enum=MotorOperationMode, mask=0xFF)


class Motor3OperationModePayload(AnonymousPayload[np.uint8]):
    """Represents the Motor3OperationMode payload."""

    __value__: MotorOperationMode = GroupMask(enum=MotorOperationMode, mask=0xFF)


class Motor0MicrostepResolutionPayload(AnonymousPayload[np.uint8]):
    """Represents the Motor0MicrostepResolution payload."""

    __value__: MicrostepResolution = GroupMask(enum=MicrostepResolution, mask=0xFF)


class Motor1MicrostepResolutionPayload(AnonymousPayload[np.uint8]):
    """Represents the Motor1MicrostepResolution payload."""

    __value__: MicrostepResolution = GroupMask(enum=MicrostepResolution, mask=0xFF)


class Motor2MicrostepResolutionPayload(AnonymousPayload[np.uint8]):
    """Represents the Motor2MicrostepResolution payload."""

    __value__: MicrostepResolution = GroupMask(enum=MicrostepResolution, mask=0xFF)


class Motor3MicrostepResolutionPayload(AnonymousPayload[np.uint8]):
    """Represents the Motor3MicrostepResolution payload."""

    __value__: MicrostepResolution = GroupMask(enum=MicrostepResolution, mask=0xFF)


class Motor0MaximumRunCurrentPayload(AnonymousPayload[np.float32]):
    """Represents the Motor0MaximumRunCurrent payload."""

    __value__: np.float32 = Field(IdentityConverter(np.float32), default=np.float32(0.2))


class Motor1MaximumRunCurrentPayload(AnonymousPayload[np.float32]):
    """Represents the Motor1MaximumRunCurrent payload."""

    __value__: np.float32 = Field(IdentityConverter(np.float32), default=np.float32(0.2))


class Motor2MaximumRunCurrentPayload(AnonymousPayload[np.float32]):
    """Represents the Motor2MaximumRunCurrent payload."""

    __value__: np.float32 = Field(IdentityConverter(np.float32), default=np.float32(0.2))


class Motor3MaximumRunCurrentPayload(AnonymousPayload[np.float32]):
    """Represents the Motor3MaximumRunCurrent payload."""

    __value__: np.float32 = Field(IdentityConverter(np.float32), default=np.float32(0.2))


class Motor0HoldCurrentReductionPayload(AnonymousPayload[np.uint8]):
    """Represents the Motor0HoldCurrentReduction payload."""

    __value__: HoldCurrentReduction = GroupMask(enum=HoldCurrentReduction, mask=0xFF)


class Motor1HoldCurrentReductionPayload(AnonymousPayload[np.uint8]):
    """Represents the Motor1HoldCurrentReduction payload."""

    __value__: HoldCurrentReduction = GroupMask(enum=HoldCurrentReduction, mask=0xFF)


class Motor2HoldCurrentReductionPayload(AnonymousPayload[np.uint8]):
    """Represents the Motor2HoldCurrentReduction payload."""

    __value__: HoldCurrentReduction = GroupMask(enum=HoldCurrentReduction, mask=0xFF)


class Motor3HoldCurrentReductionPayload(AnonymousPayload[np.uint8]):
    """Represents the Motor3HoldCurrentReduction payload."""

    __value__: HoldCurrentReduction = GroupMask(enum=HoldCurrentReduction, mask=0xFF)


class Motor0StepIntervalPayload(AnonymousPayload[np.uint16]):
    """Represents the Motor0StepInterval payload."""

    __value__: np.uint16 = Field(IdentityConverter(np.uint16), default=np.uint16(250))


class Motor1StepIntervalPayload(AnonymousPayload[np.uint16]):
    """Represents the Motor1StepInterval payload."""

    __value__: np.uint16 = Field(IdentityConverter(np.uint16), default=np.uint16(250))


class Motor2StepIntervalPayload(AnonymousPayload[np.uint16]):
    """Represents the Motor2StepInterval payload."""

    __value__: np.uint16 = Field(IdentityConverter(np.uint16), default=np.uint16(250))


class Motor3StepIntervalPayload(AnonymousPayload[np.uint16]):
    """Represents the Motor3StepInterval payload."""

    __value__: np.uint16 = Field(IdentityConverter(np.uint16), default=np.uint16(250))


class Motor0MaximumStepIntervalPayload(AnonymousPayload[np.uint16]):
    """Represents the Motor0MaximumStepInterval payload."""

    __value__: np.uint16 = Field(IdentityConverter(np.uint16), default=np.uint16(2000))


class Motor1MaximumStepIntervalPayload(AnonymousPayload[np.uint16]):
    """Represents the Motor1MaximumStepInterval payload."""

    __value__: np.uint16 = Field(IdentityConverter(np.uint16), default=np.uint16(2000))


class Motor2MaximumStepIntervalPayload(AnonymousPayload[np.uint16]):
    """Represents the Motor2MaximumStepInterval payload."""

    __value__: np.uint16 = Field(IdentityConverter(np.uint16), default=np.uint16(2000))


class Motor3MaximumStepIntervalPayload(AnonymousPayload[np.uint16]):
    """Represents the Motor3MaximumStepInterval payload."""

    __value__: np.uint16 = Field(IdentityConverter(np.uint16), default=np.uint16(2000))


class Motor0StepAccelerationIntervalPayload(AnonymousPayload[np.uint16]):
    """Represents the Motor0StepAccelerationInterval payload."""

    __value__: np.uint16 = Field(IdentityConverter(np.uint16), default=np.uint16(10))


class Motor1StepAccelerationIntervalPayload(AnonymousPayload[np.uint16]):
    """Represents the Motor1StepAccelerationInterval payload."""

    __value__: np.uint16 = Field(IdentityConverter(np.uint16), default=np.uint16(10))


class Motor2StepAccelerationIntervalPayload(AnonymousPayload[np.uint16]):
    """Represents the Motor2StepAccelerationInterval payload."""

    __value__: np.uint16 = Field(IdentityConverter(np.uint16), default=np.uint16(10))


class Motor3StepAccelerationIntervalPayload(AnonymousPayload[np.uint16]):
    """Represents the Motor3StepAccelerationInterval payload."""

    __value__: np.uint16 = Field(IdentityConverter(np.uint16), default=np.uint16(10))


class EncoderModePayload(AnonymousPayload[np.uint8]):
    """Represents the EncoderMode payload."""

    __value__: EncoderModeConfig = GroupMask(enum=EncoderModeConfig, mask=0xFF)


class EncoderSamplingRatePayload(AnonymousPayload[np.uint8]):
    """Represents the EncoderSamplingRate payload."""

    __value__: EncoderSamplingRateConfig = GroupMask(enum=EncoderSamplingRateConfig, mask=0xFF)


class Input0OpModePayload(AnonymousPayload[np.uint8]):
    """Represents the Input0OpMode payload."""

    __value__: InputOpModeConfig = GroupMask(enum=InputOpModeConfig, mask=0xFF)


class Input1OpModePayload(AnonymousPayload[np.uint8]):
    """Represents the Input1OpMode payload."""

    __value__: InputOpModeConfig = GroupMask(enum=InputOpModeConfig, mask=0xFF)


class Input2OpModePayload(AnonymousPayload[np.uint8]):
    """Represents the Input2OpMode payload."""

    __value__: InputOpModeConfig = GroupMask(enum=InputOpModeConfig, mask=0xFF)


class Input3OpModePayload(AnonymousPayload[np.uint8]):
    """Represents the Input3OpMode payload."""

    __value__: InputOpModeConfig = GroupMask(enum=InputOpModeConfig, mask=0xFF)


class InterlockEnabledPayload(AnonymousPayload[np.uint8]):
    """Represents the InterlockEnabled payload."""

    __value__: InterlockEnabledConfig = GroupMask(enum=InterlockEnabledConfig, mask=0xFF)


class AccumulatedStepsSamplingRatePayload(AnonymousPayload[np.uint8]):
    """Represents the AccumulatedStepsSamplingRate payload."""

    __value__: AccumulatedStepsSamplingRateConfig = GroupMask(
        enum=AccumulatedStepsSamplingRateConfig, mask=0xFF
    )


class MotorStoppedPayload(StructPayload[np.uint8]):
    """Represents the MotorStopped payload."""

    state: StepperMotors = BitMask(enum=StepperMotors, mask=0xF)
    """Specifies which motors are currently stopped."""

    changed: StepperMotors = BitMask(enum=StepperMotors, mask=0xF0)
    """Specifies which motor just stopped."""


class MotorOverVoltageDetectionPayload(AnonymousPayload[np.uint8]):
    """Represents the MotorOverVoltageDetection payload."""

    __value__: StepperMotors = BitMask(enum=StepperMotors)


class MotorRaisedErrorPayload(AnonymousPayload[np.uint8]):
    """Represents the MotorRaisedError payload."""

    __value__: StepperMotors = BitMask(enum=StepperMotors)


class EncodersPayload(StructPayload[np.int16], length=3):
    """Represents the Encoders payload."""

    encoder0: np.int16 = Field(IdentityConverter(np.int16))
    """The quadrature counter on port ENC 0."""

    encoder1: np.int16 = Field(IdentityConverter(np.int16), offset=1)
    """The quadrature counter on port ENC 1."""

    encoder2: np.int16 = Field(IdentityConverter(np.int16), offset=2)
    """The quadrature counter on port ENC 2."""


class DigitalInputStatePayload(AnonymousPayload[np.uint8]):
    """Represents the DigitalInputState payload."""

    __value__: DigitalInputStates = BitMask(enum=DigitalInputStates)


class DeviceStatePayload(AnonymousPayload[np.uint8]):
    """Represents the DeviceState payload."""

    __value__: DeviceStateMode = GroupMask(enum=DeviceStateMode, mask=0xFF)


class MoveRelativePayload(StructPayload[np.int32], length=4):
    """Represents the MoveRelative payload."""

    motor0: np.int32 = Field(IdentityConverter(np.int32))
    """Contains the number of steps used to move motor 0."""

    motor1: np.int32 = Field(IdentityConverter(np.int32), offset=1)
    """Contains the number of steps used to move motor 1."""

    motor2: np.int32 = Field(IdentityConverter(np.int32), offset=2)
    """Contains the number of steps used to move motor 2."""

    motor3: np.int32 = Field(IdentityConverter(np.int32), offset=3)
    """Contains the number of steps used to move motor 3."""


class MoveAbsolutePayload(StructPayload[np.int32], length=4):
    """Represents the MoveAbsolute payload."""

    motor0: np.int32 = Field(IdentityConverter(np.int32))
    """Contains the absolute position to move motor 0."""

    motor1: np.int32 = Field(IdentityConverter(np.int32), offset=1)
    """Contains the absolute position to move motor 1."""

    motor2: np.int32 = Field(IdentityConverter(np.int32), offset=2)
    """Contains the absolute position to move motor 2."""

    motor3: np.int32 = Field(IdentityConverter(np.int32), offset=3)
    """Contains the absolute position to move motor 3."""


class AccumulatedStepsPayload(StructPayload[np.int32], length=4):
    """Represents the AccumulatedSteps payload."""

    motor0: np.int32 = Field(IdentityConverter(np.int32))
    """Contains the accumulated steps of motor 0."""

    motor1: np.int32 = Field(IdentityConverter(np.int32), offset=1)
    """Contains the accumulated steps of motor 1."""

    motor2: np.int32 = Field(IdentityConverter(np.int32), offset=2)
    """Contains the accumulated steps of motor 2."""

    motor3: np.int32 = Field(IdentityConverter(np.int32), offset=3)
    """Contains the accumulated steps of motor 3."""


class MaxPositionPayload(StructPayload[np.int32], length=4):
    """Represents the MaxPosition payload."""

    motor0: np.int32 = Field(IdentityConverter(np.int32))
    """Defines the limit of the accumulated steps for the positive movement of motor 0. The device will not let the motor move further than this value."""

    motor1: np.int32 = Field(IdentityConverter(np.int32), offset=1)
    """Defines the limit of the accumulated steps for the positive movement of motor 1. The device will not let the motor move further than this value."""

    motor2: np.int32 = Field(IdentityConverter(np.int32), offset=2)
    """Defines the limit of the accumulated steps for the positive movement of motor 2. The device will not let the motor move further than this value."""

    motor3: np.int32 = Field(IdentityConverter(np.int32), offset=3)
    """Defines the limit of the accumulated steps for the positive movement of motor 3. The device will not let the motor move further than this value."""


class MinPositionPayload(StructPayload[np.int32], length=4):
    """Represents the MinPosition payload."""

    motor0: np.int32 = Field(IdentityConverter(np.int32))
    """Defines the limit of the accumulated steps for the negative movement of motor 0. The device will not let the motor move further than this value."""

    motor1: np.int32 = Field(IdentityConverter(np.int32), offset=1)
    """Defines the limit of the accumulated steps for the negative movement of motor 1. The device will not let the motor move further than this value."""

    motor2: np.int32 = Field(IdentityConverter(np.int32), offset=2)
    """Defines the limit of the accumulated steps for the negative movement of motor 2. The device will not let the motor move further than this value."""

    motor3: np.int32 = Field(IdentityConverter(np.int32), offset=3)
    """Defines the limit of the accumulated steps for the negative movement of motor 3. The device will not let the motor move further than this value."""


class StepRelativePayload(StructPayload[np.int32], length=4):
    """Represents the StepRelative payload."""

    motor0: np.int32 = Field(IdentityConverter(np.int32))
    """Starts the movement of motor 0 with the step interval defined by this register. The value's signal defines the direction."""

    motor1: np.int32 = Field(IdentityConverter(np.int32), offset=1)
    """Starts the movement of motor 1 with the step interval defined by this register. The value's signal defines the direction."""

    motor2: np.int32 = Field(IdentityConverter(np.int32), offset=2)
    """Starts the movement of motor 2 with the step interval defined by this register. The value's signal defines the direction."""

    motor3: np.int32 = Field(IdentityConverter(np.int32), offset=3)
    """Starts the movement of motor 3 with the step interval defined by this register. The value's signal defines the direction."""


class StopMotorsPayload(AnonymousPayload[np.uint8]):
    """Represents the StopMotors payload."""

    __value__: StepperMotors = BitMask(enum=StepperMotors)


class _ResetMotorsPayload(AnonymousPayload[np.uint8]):
    """Represents the ResetMotors payload."""

    __value__: StepperMotors = BitMask(enum=StepperMotors)


class ResetEncodersPayload(AnonymousPayload[np.uint8]):
    """Represents the ResetEncoders payload."""

    __value__: QuadratureEncoders = BitMask(enum=QuadratureEncoders)


class TriggerQuickMovementPayload(AnonymousPayload[np.uint8]):
    """Represents the TriggerQuickMovement payload."""

    __value__: StepperMotors = BitMask(enum=StepperMotors)


class EnableDriver(RegisterBase[StepperMotors]):
    """Enables the driver for a specific motor. If the driver is already enabled, the driver remains enabled."""

    address: ClassVar[int] = 32
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = EnableDriverPayload


class DisableDriver(RegisterBase[StepperMotors]):
    """Disables the driver for a specific stepper motor, which prevents current from being sent to the motor or load. If the driver is already disabled, the driver remains disabled."""

    address: ClassVar[int] = 33
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = DisableDriverPayload


class EnableEncoders(RegisterBase[QuadratureEncoders]):
    """Specifies a set of port quadrature counters to enable in the device."""

    address: ClassVar[int] = 34
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = EnableEncodersPayload


class DisableEncoders(RegisterBase[QuadratureEncoders]):
    """Specifies a set of port quadrature counters to disable in the device."""

    address: ClassVar[int] = 35
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = DisableEncodersPayload


class EnableDigitalInputs(RegisterBase[DigitalInputs]):
    """Specifies a set of digital inputs to enable in the device."""

    address: ClassVar[int] = 36
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = EnableDigitalInputsPayload


class DisableDigitalInputs(RegisterBase[DigitalInputs]):
    """Specifies a set of digital inputs to disable in the device."""

    address: ClassVar[int] = 37
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = DisableDigitalInputsPayload


class Motor0OperationMode(RegisterBase[MotorOperationMode]):
    """Configures the operation mode for motor 0."""

    address: ClassVar[int] = 38
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Motor0OperationModePayload


class Motor1OperationMode(RegisterBase[MotorOperationMode]):
    """Configures the operation mode for motor 1."""

    address: ClassVar[int] = 39
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Motor1OperationModePayload


class Motor2OperationMode(RegisterBase[MotorOperationMode]):
    """Configures the operation mode for motor 2."""

    address: ClassVar[int] = 40
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Motor2OperationModePayload


class Motor3OperationMode(RegisterBase[MotorOperationMode]):
    """Configures the operation mode for motor 3."""

    address: ClassVar[int] = 41
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Motor3OperationModePayload


class Motor0MicrostepResolution(RegisterBase[MicrostepResolution]):
    """Configures the microstep resolution for motor 0."""

    address: ClassVar[int] = 42
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Motor0MicrostepResolutionPayload


class Motor1MicrostepResolution(RegisterBase[MicrostepResolution]):
    """Configures the microstep resolution for motor 1."""

    address: ClassVar[int] = 43
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Motor1MicrostepResolutionPayload


class Motor2MicrostepResolution(RegisterBase[MicrostepResolution]):
    """Configures the microstep resolution for motor 2."""

    address: ClassVar[int] = 44
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Motor2MicrostepResolutionPayload


class Motor3MicrostepResolution(RegisterBase[MicrostepResolution]):
    """Configures the microstep resolution for motor 3."""

    address: ClassVar[int] = 45
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Motor3MicrostepResolutionPayload


class Motor0MaximumRunCurrent(RegisterBase[np.float32]):
    """Configures the maximum run RMS current per phase for motor 0."""

    address: ClassVar[int] = 46
    payload_type: ClassVar[PayloadType] = PayloadType.Float
    payload_class = Motor0MaximumRunCurrentPayload


class Motor1MaximumRunCurrent(RegisterBase[np.float32]):
    """Configures the maximum run RMS current per phase for motor 1."""

    address: ClassVar[int] = 47
    payload_type: ClassVar[PayloadType] = PayloadType.Float
    payload_class = Motor1MaximumRunCurrentPayload


class Motor2MaximumRunCurrent(RegisterBase[np.float32]):
    """Configures the maximum run RMS current per phase for motor 2."""

    address: ClassVar[int] = 48
    payload_type: ClassVar[PayloadType] = PayloadType.Float
    payload_class = Motor2MaximumRunCurrentPayload


class Motor3MaximumRunCurrent(RegisterBase[np.float32]):
    """Configures the maximum run RMS current per phase for motor 3."""

    address: ClassVar[int] = 49
    payload_type: ClassVar[PayloadType] = PayloadType.Float
    payload_class = Motor3MaximumRunCurrentPayload


class Motor0HoldCurrentReduction(RegisterBase[HoldCurrentReduction]):
    """Configures the hold current reduction for motor 0."""

    address: ClassVar[int] = 50
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Motor0HoldCurrentReductionPayload


class Motor1HoldCurrentReduction(RegisterBase[HoldCurrentReduction]):
    """Configures the hold current reduction for motor 1."""

    address: ClassVar[int] = 51
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Motor1HoldCurrentReductionPayload


class Motor2HoldCurrentReduction(RegisterBase[HoldCurrentReduction]):
    """Configures the hold current reduction for motor 2."""

    address: ClassVar[int] = 52
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Motor2HoldCurrentReductionPayload


class Motor3HoldCurrentReduction(RegisterBase[HoldCurrentReduction]):
    """Configures the hold current reduction for motor 3."""

    address: ClassVar[int] = 53
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Motor3HoldCurrentReductionPayload


class Motor0StepInterval(RegisterBase[np.uint16]):
    """Configures the time between step motor pulses (us) when running at nominal speed for motor 0."""

    address: ClassVar[int] = 54
    payload_type: ClassVar[PayloadType] = PayloadType.U16
    payload_class = Motor0StepIntervalPayload


class Motor1StepInterval(RegisterBase[np.uint16]):
    """Configures the time between step motor pulses (us) when running at nominal speed for motor 1."""

    address: ClassVar[int] = 55
    payload_type: ClassVar[PayloadType] = PayloadType.U16
    payload_class = Motor1StepIntervalPayload


class Motor2StepInterval(RegisterBase[np.uint16]):
    """Configures the time between step motor pulses (us) when running at nominal speed for motor 2."""

    address: ClassVar[int] = 56
    payload_type: ClassVar[PayloadType] = PayloadType.U16
    payload_class = Motor2StepIntervalPayload


class Motor3StepInterval(RegisterBase[np.uint16]):
    """Configures the time between step motor pulses (us) when running at nominal speed for motor 3."""

    address: ClassVar[int] = 57
    payload_type: ClassVar[PayloadType] = PayloadType.U16
    payload_class = Motor3StepIntervalPayload


class Motor0MaximumStepInterval(RegisterBase[np.uint16]):
    """Configures the time between step motor pulses (us) used when starting or stopping a movement for motor 0."""

    address: ClassVar[int] = 58
    payload_type: ClassVar[PayloadType] = PayloadType.U16
    payload_class = Motor0MaximumStepIntervalPayload


class Motor1MaximumStepInterval(RegisterBase[np.uint16]):
    """Configures the time between step motor pulses (us) used when starting or stopping a movement for motor 1."""

    address: ClassVar[int] = 59
    payload_type: ClassVar[PayloadType] = PayloadType.U16
    payload_class = Motor1MaximumStepIntervalPayload


class Motor2MaximumStepInterval(RegisterBase[np.uint16]):
    """Configures the time between step motor pulses (us) used when starting or stopping a movement for motor 2."""

    address: ClassVar[int] = 60
    payload_type: ClassVar[PayloadType] = PayloadType.U16
    payload_class = Motor2MaximumStepIntervalPayload


class Motor3MaximumStepInterval(RegisterBase[np.uint16]):
    """Configures the time between step motor pulses (us) used when starting or stopping a movement for motor 3."""

    address: ClassVar[int] = 61
    payload_type: ClassVar[PayloadType] = PayloadType.U16
    payload_class = Motor3MaximumStepIntervalPayload


class Motor0StepAccelerationInterval(RegisterBase[np.uint16]):
    """Configures the acceleration for motor 0. The time between step pulses is decreased by this value when accelerating and increased when decelerating."""

    address: ClassVar[int] = 62
    payload_type: ClassVar[PayloadType] = PayloadType.U16
    payload_class = Motor0StepAccelerationIntervalPayload


class Motor1StepAccelerationInterval(RegisterBase[np.uint16]):
    """Configures the acceleration for motor 1. The time between step pulses is decreased by this value when accelerating and increased when decelerating."""

    address: ClassVar[int] = 63
    payload_type: ClassVar[PayloadType] = PayloadType.U16
    payload_class = Motor1StepAccelerationIntervalPayload


class Motor2StepAccelerationInterval(RegisterBase[np.uint16]):
    """Configures the acceleration for motor 2. The time between step pulses is decreased by this value when accelerating and increased when decelerating."""

    address: ClassVar[int] = 64
    payload_type: ClassVar[PayloadType] = PayloadType.U16
    payload_class = Motor2StepAccelerationIntervalPayload


class Motor3StepAccelerationInterval(RegisterBase[np.uint16]):
    """Configures the acceleration for motor 3. The time between step pulses is decreased by this value when accelerating and increased when decelerating."""

    address: ClassVar[int] = 65
    payload_type: ClassVar[PayloadType] = PayloadType.U16
    payload_class = Motor3StepAccelerationIntervalPayload


class EncoderMode(RegisterBase[EncoderModeConfig]):
    """Configures the operation mode of the quadrature encoder."""

    address: ClassVar[int] = 66
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = EncoderModePayload


class EncoderSamplingRate(RegisterBase[EncoderSamplingRateConfig]):
    """Configures the sampling rate of the quadrature encoder event."""

    address: ClassVar[int] = 67
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = EncoderSamplingRatePayload


class Input0OpMode(RegisterBase[InputOpModeConfig]):
    """Configures the operation mode for digital input 0."""

    address: ClassVar[int] = 68
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Input0OpModePayload


class Input1OpMode(RegisterBase[InputOpModeConfig]):
    """Configures the operation mode for digital input 1."""

    address: ClassVar[int] = 69
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Input1OpModePayload


class Input2OpMode(RegisterBase[InputOpModeConfig]):
    """Configures the operation mode for digital input 2."""

    address: ClassVar[int] = 70
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Input2OpModePayload


class Input3OpMode(RegisterBase[InputOpModeConfig]):
    """Configures the operation mode for digital input 3."""

    address: ClassVar[int] = 71
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = Input3OpModePayload


class InterlockEnabled(RegisterBase[InterlockEnabledConfig]):
    """Configures the external interlock connector state required for the device to be enabled."""

    address: ClassVar[int] = 72
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = InterlockEnabledPayload


class AccumulatedStepsSamplingRate(RegisterBase[AccumulatedStepsSamplingRateConfig]):
    """Configures the dispatch rate of the accumulated steps event."""

    address: ClassVar[int] = 73
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = AccumulatedStepsSamplingRatePayload


class MotorStopped(RegisterBase[MotorStoppedPayload]):
    """Emitted when any of the motors stops."""

    address: ClassVar[int] = 74
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = MotorStoppedPayload


class MotorOverVoltageDetection(RegisterBase[StepperMotors]):
    """Contains a bit mask specifying the motor where the over voltage detection and protection mechanism occurred, which can happen when the there's a quick deceleration from a high velocity or when the motor stalls (not implemented)."""

    address: ClassVar[int] = 75
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = MotorOverVoltageDetectionPayload


class MotorRaisedError(RegisterBase[StepperMotors]):
    """Contains a bit mask specifying the motor that triggered the error which can be happen in case of short-circuit or driver temperature above 165 degrees celsius."""

    address: ClassVar[int] = 76
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = MotorRaisedErrorPayload


class Encoders(RegisterBase[EncodersPayload]):
    """Contains the quadrature encoder readings."""

    address: ClassVar[int] = 77
    payload_type: ClassVar[PayloadType] = PayloadType.S16
    payload_class = EncodersPayload


class DigitalInputState(RegisterBase[DigitalInputStates]):
    """Reflects the state of the digital input lines."""

    address: ClassVar[int] = 78
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = DigitalInputStatePayload


class DeviceState(RegisterBase[DeviceStateMode]):
    """Contains the state of the device."""

    address: ClassVar[int] = 79
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = DeviceStatePayload


class MoveRelative(RegisterBase[MoveRelativePayload]):
    """Moves all motors by the number of steps written in this array register and set the direction according to the value's signal. If a motor is disable, the user should set the value to 0."""

    address: ClassVar[int] = 80
    payload_type: ClassVar[PayloadType] = PayloadType.S32
    payload_class = MoveRelativePayload


class Motor0MoveRelative(RegisterS32):
    """Moves motor 0 by the number of steps written in this register and set the direction according to the value's signal."""

    address: ClassVar[int] = 81


class Motor1MoveRelative(RegisterS32):
    """Moves motor 1 by the number of steps written in this register and set the direction according to the value's signal."""

    address: ClassVar[int] = 82


class Motor2MoveRelative(RegisterS32):
    """Moves motor 2 by the number of steps written in this register and set the direction according to the value's signal."""

    address: ClassVar[int] = 83


class Motor3MoveRelative(RegisterS32):
    """Moves motor 3 by the number of steps written in this register and set the direction according to the value's signal."""

    address: ClassVar[int] = 84


class MoveAbsolute(RegisterBase[MoveAbsolutePayload]):
    """Moves all motors to the absolute position written in this array register. If a motor is disable, the user should set the value to 0."""

    address: ClassVar[int] = 85
    payload_type: ClassVar[PayloadType] = PayloadType.S32
    payload_class = MoveAbsolutePayload


class Motor0MoveAbsolute(RegisterS32):
    """Moves motor 0 to the absolute position written in this register."""

    address: ClassVar[int] = 86


class Motor1MoveAbsolute(RegisterS32):
    """Moves motor 1 to the absolute position written in this register."""

    address: ClassVar[int] = 87


class Motor2MoveAbsolute(RegisterS32):
    """Moves motor 2 to the absolute position written in this register."""

    address: ClassVar[int] = 88


class Motor3MoveAbsolute(RegisterS32):
    """Moves motor 3 to the absolute position written in this register."""

    address: ClassVar[int] = 89


class AccumulatedSteps(RegisterBase[AccumulatedStepsPayload]):
    """Contains the accumulated steps of all motors. Write a value to set the accumulated steps. An event will be emitted with a dispatch rate defined in AccumulatedStepsSamplingRate."""

    address: ClassVar[int] = 90
    payload_type: ClassVar[PayloadType] = PayloadType.S32
    payload_class = AccumulatedStepsPayload


class Motor0AccumulatedSteps(RegisterS32):
    """Contains the accumulated number of steps of motor 0. Write a value to set the current number of accumulated steps."""

    address: ClassVar[int] = 91


class Motor1AccumulatedSteps(RegisterS32):
    """Contains the accumulated number of steps of motor 1. Write a value to set the current number of accumulated steps."""

    address: ClassVar[int] = 92


class Motor2AccumulatedSteps(RegisterS32):
    """Contains the accumulated number of steps of motor 2. Write a value to set the current number of accumulated steps."""

    address: ClassVar[int] = 93


class Motor3AccumulatedSteps(RegisterS32):
    """Contains the accumulated number of steps of motor 3. Write a value to set the current number of accumulated steps."""

    address: ClassVar[int] = 94


class MaxPosition(RegisterBase[MaxPositionPayload]):
    """Defines the limit of the accumulated steps for the positive movement of all motors. The device will not let the motors move further than this value. A value equal to 0 will disable the limits."""

    address: ClassVar[int] = 95
    payload_type: ClassVar[PayloadType] = PayloadType.S32
    payload_class = MaxPositionPayload


class Motor0MaxPosition(RegisterS32):
    """Specifies the limit of the accumulated steps for the positive movement of motor 0. The device will not let the motor move further than this value. A value equal to 0 disables the feature."""

    address: ClassVar[int] = 96


class Motor1MaxPosition(RegisterS32):
    """Specifies the limit of the accumulated steps for the positive movement of motor 1. The device will not let the motor move further than this value. A value equal to 0 disables the feature."""

    address: ClassVar[int] = 97


class Motor2MaxPosition(RegisterS32):
    """Specifies the limit of the accumulated steps for the positive movement of motor 2. The device will not let the motor move further than this value. A value equal to 0 disables the feature."""

    address: ClassVar[int] = 98


class Motor3MaxPosition(RegisterS32):
    """Specifies the limit of the accumulated steps for the positive movement of motor 3. The device will not let the motor move further than this value. A value equal to 0 disables the feature."""

    address: ClassVar[int] = 99


class MinPosition(RegisterBase[MinPositionPayload]):
    """Defines the limit of the accumulated steps for the negative movement of all motors. The device will not let the motors move further than this value. A value equal to 0 will disable the limits."""

    address: ClassVar[int] = 100
    payload_type: ClassVar[PayloadType] = PayloadType.S32
    payload_class = MinPositionPayload


class Motor0MinPosition(RegisterS32):
    """Specifies the limit of the accumulated steps for the negative movement of motor 0. The device will not let the motor move further than this value. A value equal to 0 disables the feature."""

    address: ClassVar[int] = 101


class Motor1MinPosition(RegisterS32):
    """Specifies the limit of the accumulated steps for the negative movement of motor 1. The device will not let the motor move further than this value. A value equal to 0 disables the feature."""

    address: ClassVar[int] = 102


class Motor2MinPosition(RegisterS32):
    """Specifies the limit of the accumulated steps for the negative movement of motor 2. The device will not let the motor move further than this value. A value equal to 0 disables the feature."""

    address: ClassVar[int] = 103


class Motor3MinPosition(RegisterS32):
    """Specifies the limit of the accumulated steps for the negative movement of motor 3. The device will not let the motor move further than this value. A value equal to 0 disables the feature."""

    address: ClassVar[int] = 104


class StepRelative(RegisterBase[StepRelativePayload]):
    """Starts the movement of all motors with the step interval defined by this array. The value's signal defines the direction."""

    address: ClassVar[int] = 105
    payload_type: ClassVar[PayloadType] = PayloadType.S32
    payload_class = StepRelativePayload


class Motor0StepRelative(RegisterS32):
    """Starts the movement of motor 0 with the step interval defined by this register, disregarding the acceleration protocol. The sign of the value specifies the direction."""

    address: ClassVar[int] = 106


class Motor1StepRelative(RegisterS32):
    """Starts the movement of motor 1 with the step interval defined by this register, disregarding the acceleration protocol. The sign of the value specifies the direction."""

    address: ClassVar[int] = 107


class Motor2StepRelative(RegisterS32):
    """Starts the movement of motor 2 with the step interval defined by this register, disregarding the acceleration protocol. The sign of the value specifies the direction."""

    address: ClassVar[int] = 108


class Motor3StepRelative(RegisterS32):
    """Starts the movement of motor 3 with the step interval defined by this register, disregarding the acceleration protocol. The sign of the value specifies the direction."""

    address: ClassVar[int] = 109


class StopMotors(RegisterBase[StepperMotors]):
    """Stops the motors selected in the bit-mask immediately."""

    address: ClassVar[int] = 110
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = StopMotorsPayload


class _ResetMotors(RegisterBase[StepperMotors]):
    """Resets the internal motor driver which also clears any eventual error (not implemented)."""

    address: ClassVar[int] = 111
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = _ResetMotorsPayload


class ResetEncoders(RegisterBase[QuadratureEncoders]):
    """Resets the encoder."""

    address: ClassVar[int] = 112
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = ResetEncodersPayload


class _Reserved0(RegisterU8):
    """Contains the CFG configuration pins of the TMC2210 driver that controls motor 0."""

    address: ClassVar[int] = 113


class _Reserved1(RegisterU8):
    """Contains the CFG configuration pins of the TMC2210 driver that controls motor 1."""

    address: ClassVar[int] = 114


class _Reserved2(RegisterU8):
    """Contains the CFG configuration pins of the TMC2210 driver that controls motor 2."""

    address: ClassVar[int] = 115


class _Reserved3(RegisterU8):
    """Contains the CFG configuration pins of the TMC2210 driver that controls motor 3."""

    address: ClassVar[int] = 116


class _Reserved4(RegisterU8):
    """Contains the raw data of the digital potentiometer that controls current limit of motor 0."""

    address: ClassVar[int] = 117


class _Reserved5(RegisterU8):
    """Contains the raw data of the digital potentiometer that controls current limit of motor 1."""

    address: ClassVar[int] = 118


class _Reserved6(RegisterU8):
    """Contains the raw data of the digital potentiometer that controls current limit of motor 2."""

    address: ClassVar[int] = 119


class _Reserved7(RegisterU8):
    """Contains the raw data of the digital potentiometer that controls current limit of motor 3."""

    address: ClassVar[int] = 120


class _Reserved8(RegisterU16):
    """Reserved register, used internally by the quick movement routines."""

    address: ClassVar[int] = 121


class _Reserved9(RegisterU16):
    """Reserved register, used internally by the quick movement routines."""

    address: ClassVar[int] = 122


class _Reserved10(RegisterU16):
    """Reserved register, used internally by the quick movement routines."""

    address: ClassVar[int] = 123


class _Reserved11(RegisterU16):
    """Reserved register, used internally by the quick movement routines."""

    address: ClassVar[int] = 124


class _Reserved12(RegisterU16):
    """Reserved register, used internally by the quick movement routines."""

    address: ClassVar[int] = 125


class _Reserved13(RegisterU16):
    """Reserved register, used internally by the quick movement routines."""

    address: ClassVar[int] = 126


class _Reserved14(RegisterS16):
    """Reserved register, used internally by the quick movement routines."""

    address: ClassVar[int] = 127


class _Reserved15(RegisterS16):
    """Reserved register, used internally by the quick movement routines."""

    address: ClassVar[int] = 128


class _Reserved16(RegisterU8):
    """Reserved register."""

    address: ClassVar[int] = 129


class TriggerQuickMovement(RegisterBase[StepperMotors]):
    """Triggers the quick movement in the correspondent motor with the currently configured settings."""

    address: ClassVar[int] = 130
    payload_type: ClassVar[PayloadType] = PayloadType.U8
    payload_class = TriggerQuickMovementPayload


class Motor1QuickMovementPulseDistance(RegisterFloat):
    """Sets the single step pulse distance for a quick movement, in micrometers, for the Motor 1."""

    address: ClassVar[int] = 131


class Motor2QuickMovementPulseDistance(RegisterFloat):
    """Sets the single step pulse distance for a quick movement, in micrometers, for the Motor 2."""

    address: ClassVar[int] = 132


class Motor1QuickMovementNominalSpeed(RegisterFloat):
    """Sets the target speed for a quick movement, in millimeters per second, for the Motor 1."""

    address: ClassVar[int] = 133


class Motor2QuickMovementNominalSpeed(RegisterFloat):
    """Sets the target speed for a quick movement, in millimeters per second, for the Motor 2."""

    address: ClassVar[int] = 134


class Motor1QuickMovementInitialSpeed(RegisterFloat):
    """Sets the initial speed for a quick movement, in millimeters per second, for the Motor 1."""

    address: ClassVar[int] = 135


class Motor2QuickMovementInitialSpeed(RegisterFloat):
    """Sets the initial speed for a quick movement, in millimeters per second, for the Motor 2."""

    address: ClassVar[int] = 136


class Motor1QuickMovementAcceleration(RegisterFloat):
    """Sets the acceleration for a quick movement, in meters per second^2, for the Motor 1."""

    address: ClassVar[int] = 137


class Motor2QuickMovementAcceleration(RegisterFloat):
    """Sets the acceleration for a quick movement, in meters per second^2, for the Motor 2."""

    address: ClassVar[int] = 138


class Motor1QuickMovementDistance(RegisterFloat):
    """Sets the travel distance of a quick movement, in millimeters, for the Motor 1."""

    address: ClassVar[int] = 139


class Motor2QuickMovementDistance(RegisterFloat):
    """Sets the travel distance of a quick movement, in millimeters, for the Motor 1."""

    address: ClassVar[int] = 140


REGISTER_MAP: dict[int, type[RegisterBase[Any]]] = {
    **_CORE_REGISTER_MAP,
    32: EnableDriver,
    33: DisableDriver,
    34: EnableEncoders,
    35: DisableEncoders,
    36: EnableDigitalInputs,
    37: DisableDigitalInputs,
    38: Motor0OperationMode,
    39: Motor1OperationMode,
    40: Motor2OperationMode,
    41: Motor3OperationMode,
    42: Motor0MicrostepResolution,
    43: Motor1MicrostepResolution,
    44: Motor2MicrostepResolution,
    45: Motor3MicrostepResolution,
    46: Motor0MaximumRunCurrent,
    47: Motor1MaximumRunCurrent,
    48: Motor2MaximumRunCurrent,
    49: Motor3MaximumRunCurrent,
    50: Motor0HoldCurrentReduction,
    51: Motor1HoldCurrentReduction,
    52: Motor2HoldCurrentReduction,
    53: Motor3HoldCurrentReduction,
    54: Motor0StepInterval,
    55: Motor1StepInterval,
    56: Motor2StepInterval,
    57: Motor3StepInterval,
    58: Motor0MaximumStepInterval,
    59: Motor1MaximumStepInterval,
    60: Motor2MaximumStepInterval,
    61: Motor3MaximumStepInterval,
    62: Motor0StepAccelerationInterval,
    63: Motor1StepAccelerationInterval,
    64: Motor2StepAccelerationInterval,
    65: Motor3StepAccelerationInterval,
    66: EncoderMode,
    67: EncoderSamplingRate,
    68: Input0OpMode,
    69: Input1OpMode,
    70: Input2OpMode,
    71: Input3OpMode,
    72: InterlockEnabled,
    73: AccumulatedStepsSamplingRate,
    74: MotorStopped,
    75: MotorOverVoltageDetection,
    76: MotorRaisedError,
    77: Encoders,
    78: DigitalInputState,
    79: DeviceState,
    80: MoveRelative,
    81: Motor0MoveRelative,
    82: Motor1MoveRelative,
    83: Motor2MoveRelative,
    84: Motor3MoveRelative,
    85: MoveAbsolute,
    86: Motor0MoveAbsolute,
    87: Motor1MoveAbsolute,
    88: Motor2MoveAbsolute,
    89: Motor3MoveAbsolute,
    90: AccumulatedSteps,
    91: Motor0AccumulatedSteps,
    92: Motor1AccumulatedSteps,
    93: Motor2AccumulatedSteps,
    94: Motor3AccumulatedSteps,
    95: MaxPosition,
    96: Motor0MaxPosition,
    97: Motor1MaxPosition,
    98: Motor2MaxPosition,
    99: Motor3MaxPosition,
    100: MinPosition,
    101: Motor0MinPosition,
    102: Motor1MinPosition,
    103: Motor2MinPosition,
    104: Motor3MinPosition,
    105: StepRelative,
    106: Motor0StepRelative,
    107: Motor1StepRelative,
    108: Motor2StepRelative,
    109: Motor3StepRelative,
    110: StopMotors,
    111: _ResetMotors,
    112: ResetEncoders,
    113: _Reserved0,
    114: _Reserved1,
    115: _Reserved2,
    116: _Reserved3,
    117: _Reserved4,
    118: _Reserved5,
    119: _Reserved6,
    120: _Reserved7,
    121: _Reserved8,
    122: _Reserved9,
    123: _Reserved10,
    124: _Reserved11,
    125: _Reserved12,
    126: _Reserved13,
    127: _Reserved14,
    128: _Reserved15,
    129: _Reserved16,
    130: TriggerQuickMovement,
    131: Motor1QuickMovementPulseDistance,
    132: Motor2QuickMovementPulseDistance,
    133: Motor1QuickMovementNominalSpeed,
    134: Motor2QuickMovementNominalSpeed,
    135: Motor1QuickMovementInitialSpeed,
    136: Motor2QuickMovementInitialSpeed,
    137: Motor1QuickMovementAcceleration,
    138: Motor2QuickMovementAcceleration,
    139: Motor1QuickMovementDistance,
    140: Motor2QuickMovementDistance,
}
