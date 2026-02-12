# Copyright (c) 2022-2024, The Isaac Lab Project Developers.
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

from __future__ import annotations

import isaaclab.sim as sim_utils
from isaaclab.actuators import DCMotorCfg, ImplicitActuatorCfg, IdealPDActuatorCfg, DelayedPDActuatorCfg

from isaaclab.assets.articulation import ArticulationCfg

from lab.flamingo.assets.wheel import CAMEL_ASSETS_DATA_DIR

TWO_WHEEL_CFG = ArticulationCfg(
    spawn=sim_utils.UrdfFileCfg(
        fix_base=False,
        merge_fixed_joints=True,
        replace_cylinders_with_capsules=True,
        asset_path=f"{CAMEL_ASSETS_DATA_DIR}/Robots/wheel/bipedal_wheel_leg_jump.urdf",
        activate_contact_sensors=True,
        rigid_props=sim_utils.RigidBodyPropertiesCfg(
            disable_gravity=False,
            retain_accelerations=False,
            linear_damping=0.0,
            angular_damping=0.0,
            max_linear_velocity=1000.0,
            max_angular_velocity=1000.0,
            max_depenetration_velocity=1.0,
        ),
        articulation_props=sim_utils.ArticulationRootPropertiesCfg(
            enabled_self_collisions=True, solver_position_iteration_count=8, solver_velocity_iteration_count=4
        ),
        joint_drive=sim_utils.UrdfConverterCfg.JointDriveCfg(
            gains=sim_utils.UrdfConverterCfg.JointDriveCfg.PDGainsCfg(stiffness=0.0, damping=0.0)
        ),
    ),
    init_state=ArticulationCfg.InitialStateCfg(
        pos=(0.0, 0.0, 0.95),
        joint_pos={
            ".*_hip_joint": -0.20,
            ".*_knee_joint":-1.0,
            ".*_wheel_joint": -0.0,
            },
        joint_vel={".*": 0.0},
    ),
    soft_joint_pos_limit_factor=0.9,
    actuators={
        "legs": DelayedPDActuatorCfg(
            joint_names_expr=[
                ".*_hip_joint",
                ".*_knee_joint",
            ],
            effort_limit_sim=300.0,
            saturation_effort=300.0,

            stiffness={
                ".*_hip_joint": 300.0,
                ".*_knee_joint": 900.0,
            },
            damping={
                ".*_hip_joint": 20.0,
                ".*_knee_joint": 25.0,
            },
            armature={
                ".*_hip_joint": 0.01,
                ".*_knee_joint": 0.01,
            },
            velocity_limit=12.0,
            velocity_limit_sim=12.0,
        ),

        "wheels": DelayedPDActuatorCfg(
            joint_names_expr=[
                ".*_wheel_joint",
            ],
            effort_limit_sim=120.0,
            saturation_effort=120.0,
            stiffness=0.0,     # 중요: wheel은 passive하게
            damping=1.0,
            armature=0.005,
            velocity_limit=30.0,
            velocity_limit_sim=30.0,
        ),
    }
)