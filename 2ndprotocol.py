import json
from opentrons import protocol_api, types

metadata = {
    "protocolName": "2ndprotocol",
    "author": "MCS_EnGeL",
    "description": "This protocol contains the 1st and 2nd wash of 80% EtOH. ",
    "created": "2025-06-03T21:55:25.389Z",
    "lastModified": "2025-09-19T15:35:40.217Z",
    "protocolDesigner": "8.5.3",
    "source": "Protocol Designer",
}

requirements = {"robotType": "OT-2", "apiLevel": "2.24"}

def run(protocol: protocol_api.ProtocolContext) -> None:
    # Load Modules:
    magnetic_module_1 = protocol.load_module("magneticModuleV2", "6")

    # Load Labware:
    reservoir_1 = protocol.load_labware(
        "nest_1_reservoir_195ml",
        location="9",
        namespace="opentrons",
        version=2,
    )
    reservoir_2 = protocol.load_labware(
        "nest_12_reservoir_15ml",
        location="2",
        namespace="opentrons",
        version=1,
    )
    reservoir_3 = protocol.load_labware(
        "nest_12_reservoir_15ml",
        location="3",
        namespace="opentrons",
        version=1,
    )
    well_plate_1 = magnetic_module_1.load_labware(
        "nest_96_wellplate_2ml_deep",
        namespace="opentrons",
        version=2,
    )
    tip_rack_1 = protocol.load_labware(
        "opentrons_96_filtertiprack_200ul",
        location="4",
        namespace="opentrons",
        version=1,
    )
    tip_rack_4 = protocol.load_labware(
        "opentrons_96_filtertiprack_200ul",
        location="5",
        label="Opentrons OT-2 96 Filter Tip Rack 200 µL (1)",
        namespace="opentrons",
        version=1,
    )
    tip_rack_2 = protocol.load_labware(
        "opentrons_96_filtertiprack_200ul",
        location="7",
        label="Opentrons OT-2 96 Filter Tip Rack 200 µL (2)",
        namespace="opentrons",
        version=1,
    )
    tip_rack_3 = protocol.load_labware(
        "opentrons_96_filtertiprack_200ul",
        location="8",
        label="Opentrons OT-2 96 Filter Tip Rack 200 µL (3)",
        namespace="opentrons",
        version=1,
    )
    tip_rack_5 = protocol.load_labware(
        "opentrons_96_filtertiprack_200ul",
        location="10",
        label="Opentrons OT-2 96 Filter Tip Rack 200 µL (4)",
        namespace="opentrons",
        version=1,
    )
    tip_rack_6 = protocol.load_labware(
        "opentrons_96_filtertiprack_200ul",
        location="11",
        label="Opentrons OT-2 96 Filter Tip Rack 200 µL (5)",
        namespace="opentrons",
        version=1,
    )
    tip_rack_7 = protocol.load_labware(
        "opentrons_96_filtertiprack_200ul",
        location=protocol_api.OFF_DECK,
        label="Opentrons OT-2 96 Filter Tip Rack 200 µL (6)",
        namespace="opentrons",
        version=1,
    )
    tip_rack_8 = protocol.load_labware(
        "opentrons_96_filtertiprack_200ul",
        location=protocol_api.OFF_DECK,
        label="Opentrons OT-2 96 Filter Tip Rack 200 µL (7)",
        namespace="opentrons",
        version=1,
    )
    tip_rack_9 = protocol.load_labware(
        "opentrons_96_filtertiprack_200ul",
        location=protocol_api.OFF_DECK,
        label="Opentrons OT-2 96 Filter Tip Rack 200 µL (8)",
        namespace="opentrons",
        version=1,
    )
    tip_rack_10 = protocol.load_labware(
        "opentrons_96_filtertiprack_200ul",
        location=protocol_api.OFF_DECK,
        label="Opentrons OT-2 96 Filter Tip Rack 200 µL (9)",
        namespace="opentrons",
        version=1,
    )
    tip_rack_11 = protocol.load_labware(
        "opentrons_96_filtertiprack_200ul",
        location=protocol_api.OFF_DECK,
        label="Opentrons OT-2 96 Filter Tip Rack 200 µL (10)",
        namespace="opentrons",
        version=1,
    )
    tip_rack_12 = protocol.load_labware(
        "opentrons_96_filtertiprack_200ul",
        location=protocol_api.OFF_DECK,
        label="Opentrons OT-2 96 Filter Tip Rack 200 µL (11)",
        namespace="opentrons",
        version=1,
    )
    tip_rack_13 = protocol.load_labware(
        "opentrons_96_filtertiprack_200ul",
        location=protocol_api.OFF_DECK,
        label="Opentrons OT-2 96 Filter Tip Rack 200 µL (12)",
        namespace="opentrons",
        version=1,
    )

    # Load Pipettes:
    pipette_right = protocol.load_instrument(
        "p300_multi_gen2", "right", tip_racks=[tip_rack_1, tip_rack_4, tip_rack_2, tip_rack_3, tip_rack_5, tip_rack_6, tip_rack_7, tip_rack_8, tip_rack_9, tip_rack_10, tip_rack_11, tip_rack_12, tip_rack_13],
    )

    # Define Liquids:
    liquid_1 = protocol.define_liquid(
        "WN_solution",
        description="Add EtOH previously.",
        display_color="#ffd600ff",
    )
    liquid_2 = protocol.define_liquid(
        "etOH_80%",
        description="Prepare freshly 80% (v/v) EtOH",
        display_color="#9dffd8ff",
    )
    liquid_3 = protocol.define_liquid(
        "elution_buffer",
        description="Modification: 50ul instead of 100ul to optimize DNA yield",
        display_color="#111fe4ff",
    )

    # Load Liquids:
    reservoir_2.load_liquid(
        wells=[
            "A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8",
            "A9", "A10", "A11", "A12"
        ],
        liquid=liquid_2,
        volume=8800,
    )
    reservoir_3.load_liquid(
        wells=[
            "A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8",
            "A9", "A10", "A11", "A12"
        ],
        liquid=liquid_2,
        volume=8800,
    )
    well_plate_1.load_liquid(
        wells=[
            "A1", "B1", "C1", "D1", "E1", "F1", "G1", "H1",
            "A2", "B2", "C2", "D2", "E2", "F2", "G2", "H2",
            "A3", "B3", "C3", "D3", "E3", "F3", "G3", "H3",
            "A4", "B4", "C4", "D4", "E4", "F4", "G4", "H4",
            "A5", "B5", "C5", "D5", "E5", "F5", "G5", "H5",
            "A6", "B6", "C6", "D6", "E6", "F6", "G6", "H6",
            "A7", "B7", "C7", "D7", "E7", "F7", "G7", "H7",
            "A8", "B8", "C8", "D8", "E8", "F8", "G8", "H8",
            "A9", "B9", "C9", "D9", "E9", "F9", "G9", "H9",
            "A10", "B10", "C10", "D10", "E10", "F10", "G10", "H10",
            "A11", "B11", "C11", "D11", "E11", "F11", "G11", "H11",
            "A12", "B12", "C12", "D12", "E12", "F12", "G12", "H12"
        ],
        liquid=liquid_1,
        volume=1000,
    )

    # PROTOCOL STEPS

    # Step 1:
    magnetic_module_1.engage(height_from_base=4)

    # Step 2:
    protocol.delay(seconds=300)

    # Step 3:
    pipette_right.transfer_with_liquid_class(
        volume=1000,
        source=[well_plate_1["A1"], well_plate_1["A2"], well_plate_1["A3"], well_plate_1["A4"], well_plate_1["A5"], well_plate_1["A6"], well_plate_1["A7"], well_plate_1["A8"], well_plate_1["A9"], well_plate_1["A10"], well_plate_1["A11"], well_plate_1["A12"]],
        dest=[reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"]],
        new_tip="per source",
        trash_location=protocol.fixed_trash,
        group_wells=False,
        keep_last_tip=True,
        liquid_class=protocol.define_liquid_class(
            name="transfer_step_3",
            properties={"p300_multi_gen2": {"opentrons/opentrons_96_filtertiprack_200ul/1": {
                "aspirate": {
                    "aspirate_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 40)],
                    "pre_wet": False,
                    "correction_by_volume": [(0, 0)],
                    "delay": {"enabled": False},
                    "mix": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                    },
                },
                "dispense": {
                    "dispense_position": {
                        "offset": {"x": 0, "y": 0, "z": 15},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 85)],
                    "delay": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 20)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                        "blowout": {"enabled": True, "location": "destination", "flow_rate": 94},
                    },
                    "correction_by_volume": [(0, 0)],
                    "push_out_by_volume": [(0, 0)],
                    "mix": {"enabled": False},
                },
            }}},
        ),
    )
    pipette_right.drop_tip()

    # Step 4:
    magnetic_module_1.disengage()

    # Step 5:
    pipette_right.transfer_with_liquid_class(
        volume=200,
        source=[reservoir_2["A1"], reservoir_2["A2"], reservoir_2["A3"], reservoir_2["A4"], reservoir_2["A5"], reservoir_2["A6"], reservoir_2["A7"], reservoir_2["A8"], reservoir_2["A9"], reservoir_2["A10"], reservoir_2["A11"], reservoir_2["A12"]],
        dest=[well_plate_1["A1"], well_plate_1["A2"], well_plate_1["A3"], well_plate_1["A4"], well_plate_1["A5"], well_plate_1["A6"], well_plate_1["A7"], well_plate_1["A8"], well_plate_1["A9"], well_plate_1["A10"], well_plate_1["A11"], well_plate_1["A12"]],
        new_tip="always",
        trash_location=protocol.fixed_trash,
        group_wells=False,
        keep_last_tip=True,
        liquid_class=protocol.define_liquid_class(
            name="transfer_step_5",
            properties={"p300_multi_gen2": {"opentrons/opentrons_96_filtertiprack_200ul/1": {
                "aspirate": {
                    "aspirate_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 94)],
                    "pre_wet": False,
                    "correction_by_volume": [(0, 0)],
                    "delay": {"enabled": False},
                    "mix": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                    },
                },
                "dispense": {
                    "dispense_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 250)],
                    "delay": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                        "blowout": {"enabled": False},
                    },
                    "correction_by_volume": [(0, 0)],
                    "push_out_by_volume": [(0, 0)],
                    "mix": {"enabled": False},
                },
            }}},
        ),
    )
    pipette_right.drop_tip()

    # Step 6:
    pipette_right.transfer_with_liquid_class(
        volume=200,
        source=[reservoir_2["A1"], reservoir_2["A2"], reservoir_2["A3"], reservoir_2["A4"], reservoir_2["A5"], reservoir_2["A6"], reservoir_2["A7"], reservoir_2["A8"], reservoir_2["A9"], reservoir_2["A10"], reservoir_2["A11"], reservoir_2["A12"]],
        dest=[well_plate_1["A1"], well_plate_1["A2"], well_plate_1["A3"], well_plate_1["A4"], well_plate_1["A5"], well_plate_1["A6"], well_plate_1["A7"], well_plate_1["A8"], well_plate_1["A9"], well_plate_1["A10"], well_plate_1["A11"], well_plate_1["A12"]],
        new_tip="always",
        trash_location=protocol.fixed_trash,
        group_wells=False,
        keep_last_tip=True,
        liquid_class=protocol.define_liquid_class(
            name="transfer_step_6",
            properties={"p300_multi_gen2": {"opentrons/opentrons_96_filtertiprack_200ul/1": {
                "aspirate": {
                    "aspirate_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 94)],
                    "pre_wet": False,
                    "correction_by_volume": [(0, 0)],
                    "delay": {"enabled": False},
                    "mix": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                    },
                },
                "dispense": {
                    "dispense_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 250)],
                    "delay": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                        "blowout": {"enabled": False},
                    },
                    "correction_by_volume": [(0, 0)],
                    "push_out_by_volume": [(0, 0)],
                    "mix": {"enabled": False},
                },
            }}},
        ),
    )
    pipette_right.drop_tip()

    # Step 7:
    pipette_right.transfer_with_liquid_class(
        volume=200,
        source=[reservoir_2["A1"], reservoir_2["A2"], reservoir_2["A3"], reservoir_2["A4"], reservoir_2["A5"], reservoir_2["A6"], reservoir_2["A7"], reservoir_2["A8"], reservoir_2["A9"], reservoir_2["A10"], reservoir_2["A11"], reservoir_2["A12"]],
        dest=[well_plate_1["A1"], well_plate_1["A2"], well_plate_1["A3"], well_plate_1["A4"], well_plate_1["A5"], well_plate_1["A6"], well_plate_1["A7"], well_plate_1["A8"], well_plate_1["A9"], well_plate_1["A10"], well_plate_1["A11"], well_plate_1["A12"]],
        new_tip="always",
        trash_location=protocol.fixed_trash,
        group_wells=False,
        keep_last_tip=True,
        liquid_class=protocol.define_liquid_class(
            name="transfer_step_7",
            properties={"p300_multi_gen2": {"opentrons/opentrons_96_filtertiprack_200ul/1": {
                "aspirate": {
                    "aspirate_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 94)],
                    "pre_wet": False,
                    "correction_by_volume": [(0, 0)],
                    "delay": {"enabled": False},
                    "mix": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                    },
                },
                "dispense": {
                    "dispense_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 250)],
                    "delay": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                        "blowout": {"enabled": False},
                    },
                    "correction_by_volume": [(0, 0)],
                    "push_out_by_volume": [(0, 0)],
                    "mix": {"enabled": False},
                },
            }}},
        ),
    )
    pipette_right.drop_tip()

    # Step 8:
    pipette_right.transfer_with_liquid_class(
        volume=200,
        source=[reservoir_2["A1"], reservoir_2["A2"], reservoir_2["A3"], reservoir_2["A4"], reservoir_2["A5"], reservoir_2["A6"], reservoir_2["A7"], reservoir_2["A8"], reservoir_2["A9"], reservoir_2["A10"], reservoir_2["A11"], reservoir_2["A12"]],
        dest=[well_plate_1["A1"], well_plate_1["A2"], well_plate_1["A3"], well_plate_1["A4"], well_plate_1["A5"], well_plate_1["A6"], well_plate_1["A7"], well_plate_1["A8"], well_plate_1["A9"], well_plate_1["A10"], well_plate_1["A11"], well_plate_1["A12"]],
        new_tip="always",
        trash_location=protocol.fixed_trash,
        group_wells=False,
        keep_last_tip=True,
        liquid_class=protocol.define_liquid_class(
            name="transfer_step_8",
            properties={"p300_multi_gen2": {"opentrons/opentrons_96_filtertiprack_200ul/1": {
                "aspirate": {
                    "aspirate_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 94)],
                    "pre_wet": False,
                    "correction_by_volume": [(0, 0)],
                    "delay": {"enabled": False},
                    "mix": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                    },
                },
                "dispense": {
                    "dispense_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 250)],
                    "delay": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                        "blowout": {"enabled": False},
                    },
                    "correction_by_volume": [(0, 0)],
                    "push_out_by_volume": [(0, 0)],
                    "mix": {"enabled": False},
                },
            }}},
        ),
    )
    pipette_right.drop_tip()

    # Step 9:
    pipette_right.transfer_with_liquid_class(
        volume=200,
        source=[reservoir_2["A1"], reservoir_2["A2"], reservoir_2["A3"], reservoir_2["A4"], reservoir_2["A5"], reservoir_2["A6"], reservoir_2["A7"], reservoir_2["A8"], reservoir_2["A9"], reservoir_2["A10"], reservoir_2["A11"], reservoir_2["A12"]],
        dest=[well_plate_1["A1"], well_plate_1["A2"], well_plate_1["A3"], well_plate_1["A4"], well_plate_1["A5"], well_plate_1["A6"], well_plate_1["A7"], well_plate_1["A8"], well_plate_1["A9"], well_plate_1["A10"], well_plate_1["A11"], well_plate_1["A12"]],
        new_tip="always",
        trash_location=protocol.fixed_trash,
        group_wells=False,
        keep_last_tip=True,
        liquid_class=protocol.define_liquid_class(
            name="transfer_step_9",
            properties={"p300_multi_gen2": {"opentrons/opentrons_96_filtertiprack_200ul/1": {
                "aspirate": {
                    "aspirate_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 94)],
                    "pre_wet": False,
                    "correction_by_volume": [(0, 0)],
                    "delay": {"enabled": False},
                    "mix": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                    },
                },
                "dispense": {
                    "dispense_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 250)],
                    "delay": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                        "blowout": {"enabled": False},
                    },
                    "correction_by_volume": [(0, 0)],
                    "push_out_by_volume": [(0, 0)],
                    "mix": {"enabled": False},
                },
            }}},
        ),
    )
    pipette_right.drop_tip()

    # Step 10:
    protocol.pause("MIXXXX")

    # Step 11:
    protocol.delay(seconds=120)

    # Step 12:
    protocol.move_labware(tip_rack_1, protocol_api.OFF_DECK)

    # Step 13:
    protocol.move_labware(tip_rack_4, protocol_api.OFF_DECK)

    # Step 14:
    protocol.move_labware(tip_rack_2, protocol_api.OFF_DECK)

    # Step 15:
    protocol.move_labware(tip_rack_3, protocol_api.OFF_DECK)

    # Step 16:
    protocol.move_labware(tip_rack_5, protocol_api.OFF_DECK)

    # Step 17:
    protocol.move_labware(tip_rack_6, protocol_api.OFF_DECK)

    # Step 18:
    protocol.move_labware(tip_rack_7, "4")

    # Step 19:
    protocol.move_labware(tip_rack_8, "5")

    # Step 20:
    protocol.move_labware(tip_rack_9, "7")

    # Step 21:
    protocol.move_labware(tip_rack_10, "8")

    # Step 22:
    protocol.move_labware(tip_rack_11, "10")

    # Step 23:
    protocol.move_labware(tip_rack_12, "11")

    # Step 24:
    pipette_right.pick_up_tip(location=tip_rack_7)
    pipette_right.mix(
        repetitions=5,
        volume=200,
        location=well_plate_1["A1"].bottom(z=1),
        aspirate_flow_rate=250,
        dispense_flow_rate=250,
        final_push_out=0,
    )
    pipette_right.flow_rate.blow_out = 94
    pipette_right.blow_out(well_plate_1["A1"].top())
    pipette_right.drop_tip()
    pipette_right.pick_up_tip(location=tip_rack_7)
    pipette_right.prepare_to_aspirate()
    pipette_right.mix(
        repetitions=5,
        volume=200,
        location=well_plate_1["A2"].bottom(z=1),
        aspirate_flow_rate=250,
        dispense_flow_rate=250,
        final_push_out=0,
    )
    pipette_right.flow_rate.blow_out = 94
    pipette_right.blow_out(well_plate_1["A2"].top())
    pipette_right.drop_tip()
    pipette_right.pick_up_tip(location=tip_rack_7)
    pipette_right.prepare_to_aspirate()
    pipette_right.mix(
        repetitions=5,
        volume=200,
        location=well_plate_1["A3"].bottom(z=1),
        aspirate_flow_rate=250,
        dispense_flow_rate=250,
        final_push_out=0,
    )
    pipette_right.flow_rate.blow_out = 94
    pipette_right.blow_out(well_plate_1["A3"].top())
    pipette_right.drop_tip()
    pipette_right.pick_up_tip(location=tip_rack_7)
    pipette_right.prepare_to_aspirate()
    pipette_right.mix(
        repetitions=5,
        volume=200,
        location=well_plate_1["A4"].bottom(z=1),
        aspirate_flow_rate=250,
        dispense_flow_rate=250,
        final_push_out=0,
    )
    pipette_right.flow_rate.blow_out = 94
    pipette_right.blow_out(well_plate_1["A4"].top())
    pipette_right.drop_tip()
    pipette_right.pick_up_tip(location=tip_rack_7)
    pipette_right.prepare_to_aspirate()
    pipette_right.mix(
        repetitions=5,
        volume=200,
        location=well_plate_1["A5"].bottom(z=1),
        aspirate_flow_rate=250,
        dispense_flow_rate=250,
        final_push_out=0,
    )
    pipette_right.flow_rate.blow_out = 94
    pipette_right.blow_out(well_plate_1["A5"].top())
    pipette_right.drop_tip()
    pipette_right.pick_up_tip(location=tip_rack_7)
    pipette_right.prepare_to_aspirate()
    pipette_right.mix(
        repetitions=5,
        volume=200,
        location=well_plate_1["A6"].bottom(z=1),
        aspirate_flow_rate=250,
        dispense_flow_rate=250,
        final_push_out=0,
    )
    pipette_right.flow_rate.blow_out = 94
    pipette_right.blow_out(well_plate_1["A6"].top())
    pipette_right.drop_tip()
    pipette_right.pick_up_tip(location=tip_rack_7)
    pipette_right.prepare_to_aspirate()
    pipette_right.mix(
        repetitions=5,
        volume=200,
        location=well_plate_1["A7"].bottom(z=1),
        aspirate_flow_rate=250,
        dispense_flow_rate=250,
        final_push_out=0,
    )
    pipette_right.flow_rate.blow_out = 94
    pipette_right.blow_out(well_plate_1["A7"].top())
    pipette_right.drop_tip()
    pipette_right.pick_up_tip(location=tip_rack_7)
    pipette_right.prepare_to_aspirate()
    pipette_right.mix(
        repetitions=5,
        volume=200,
        location=well_plate_1["A8"].bottom(z=1),
        aspirate_flow_rate=250,
        dispense_flow_rate=250,
        final_push_out=0,
    )
    pipette_right.flow_rate.blow_out = 94
    pipette_right.blow_out(well_plate_1["A8"].top())
    pipette_right.drop_tip()
    pipette_right.pick_up_tip(location=tip_rack_7)
    pipette_right.prepare_to_aspirate()
    pipette_right.mix(
        repetitions=5,
        volume=200,
        location=well_plate_1["A9"].bottom(z=1),
        aspirate_flow_rate=250,
        dispense_flow_rate=250,
        final_push_out=0,
    )
    pipette_right.flow_rate.blow_out = 94
    pipette_right.blow_out(well_plate_1["A9"].top())
    pipette_right.drop_tip()
    pipette_right.pick_up_tip(location=tip_rack_7)
    pipette_right.prepare_to_aspirate()
    pipette_right.mix(
        repetitions=5,
        volume=200,
        location=well_plate_1["A10"].bottom(z=1),
        aspirate_flow_rate=250,
        dispense_flow_rate=250,
        final_push_out=0,
    )
    pipette_right.flow_rate.blow_out = 94
    pipette_right.blow_out(well_plate_1["A10"].top())
    pipette_right.drop_tip()
    pipette_right.pick_up_tip(location=tip_rack_7)
    pipette_right.prepare_to_aspirate()
    pipette_right.mix(
        repetitions=5,
        volume=200,
        location=well_plate_1["A11"].bottom(z=1),
        aspirate_flow_rate=250,
        dispense_flow_rate=250,
        final_push_out=0,
    )
    pipette_right.flow_rate.blow_out = 94
    pipette_right.blow_out(well_plate_1["A11"].top())
    pipette_right.drop_tip()
    pipette_right.pick_up_tip(location=tip_rack_7)
    pipette_right.prepare_to_aspirate()
    pipette_right.mix(
        repetitions=5,
        volume=200,
        location=well_plate_1["A12"].bottom(z=1),
        aspirate_flow_rate=250,
        dispense_flow_rate=250,
        final_push_out=0,
    )
    pipette_right.flow_rate.blow_out = 94
    pipette_right.blow_out(well_plate_1["A12"].top())
    pipette_right.drop_tip()

    # Step 25:
    magnetic_module_1.engage(height_from_base=4)

    # Step 26:
    protocol.delay(seconds=240)

    # Step 27:
    pipette_right.transfer_with_liquid_class(
        volume=1000,
        source=[well_plate_1["A1"], well_plate_1["A2"], well_plate_1["A3"], well_plate_1["A4"], well_plate_1["A5"], well_plate_1["A6"], well_plate_1["A7"], well_plate_1["A8"], well_plate_1["A9"], well_plate_1["A10"], well_plate_1["A11"], well_plate_1["A12"]],
        dest=[reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"], reservoir_1["A1"]],
        new_tip="per source",
        trash_location=protocol.fixed_trash,
        group_wells=False,
        keep_last_tip=True,
        liquid_class=protocol.define_liquid_class(
            name="transfer_step_27",
            properties={"p300_multi_gen2": {"opentrons/opentrons_96_filtertiprack_200ul/1": {
                "aspirate": {
                    "aspirate_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 40)],
                    "pre_wet": False,
                    "correction_by_volume": [(0, 0)],
                    "delay": {"enabled": False},
                    "mix": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 20)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                    },
                },
                "dispense": {
                    "dispense_position": {
                        "offset": {"x": 0, "y": 0, "z": 18},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 70)],
                    "delay": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                        "blowout": {"enabled": False},
                    },
                    "correction_by_volume": [(0, 0)],
                    "push_out_by_volume": [(0, 0)],
                    "mix": {"enabled": False},
                },
            }}},
        ),
    )
    pipette_right.drop_tip()

    # Step 28:
    protocol.pause("Change wash trash (slot 9)")

    # Step 29:
    magnetic_module_1.disengage()

    # Step 30:
    pipette_right.transfer_with_liquid_class(
        volume=200,
        source=[reservoir_3["A1"], reservoir_3["A2"], reservoir_3["A3"], reservoir_3["A4"], reservoir_3["A5"], reservoir_3["A6"], reservoir_3["A7"], reservoir_3["A8"], reservoir_3["A9"], reservoir_3["A10"], reservoir_3["A11"], reservoir_3["A12"]],
        dest=[well_plate_1["A1"], well_plate_1["A2"], well_plate_1["A3"], well_plate_1["A4"], well_plate_1["A5"], well_plate_1["A6"], well_plate_1["A7"], well_plate_1["A8"], well_plate_1["A9"], well_plate_1["A10"], well_plate_1["A11"], well_plate_1["A12"]],
        new_tip="always",
        trash_location=protocol.fixed_trash,
        group_wells=False,
        keep_last_tip=True,
        liquid_class=protocol.define_liquid_class(
            name="transfer_step_30",
            properties={"p300_multi_gen2": {"opentrons/opentrons_96_filtertiprack_200ul/1": {
                "aspirate": {
                    "aspirate_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 100)],
                    "pre_wet": False,
                    "correction_by_volume": [(0, 0)],
                    "delay": {"enabled": False},
                    "mix": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                    },
                },
                "dispense": {
                    "dispense_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 250)],
                    "delay": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                        "blowout": {"enabled": False},
                    },
                    "correction_by_volume": [(0, 0)],
                    "push_out_by_volume": [(0, 0)],
                    "mix": {"enabled": False},
                },
            }}},
        ),
    )
    pipette_right.drop_tip()

    # Step 31:
    pipette_right.transfer_with_liquid_class(
        volume=200,
        source=[reservoir_3["A1"], reservoir_3["A2"], reservoir_3["A3"], reservoir_3["A4"], reservoir_3["A5"], reservoir_3["A6"], reservoir_3["A7"], reservoir_3["A8"], reservoir_3["A9"], reservoir_3["A10"], reservoir_3["A11"], reservoir_3["A12"]],
        dest=[well_plate_1["A1"], well_plate_1["A2"], well_plate_1["A3"], well_plate_1["A4"], well_plate_1["A5"], well_plate_1["A6"], well_plate_1["A7"], well_plate_1["A8"], well_plate_1["A9"], well_plate_1["A10"], well_plate_1["A11"], well_plate_1["A12"]],
        new_tip="always",
        trash_location=protocol.fixed_trash,
        group_wells=False,
        keep_last_tip=True,
        liquid_class=protocol.define_liquid_class(
            name="transfer_step_31",
            properties={"p300_multi_gen2": {"opentrons/opentrons_96_filtertiprack_200ul/1": {
                "aspirate": {
                    "aspirate_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 100)],
                    "pre_wet": False,
                    "correction_by_volume": [(0, 0)],
                    "delay": {"enabled": False},
                    "mix": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                    },
                },
                "dispense": {
                    "dispense_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 250)],
                    "delay": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                        "blowout": {"enabled": False},
                    },
                    "correction_by_volume": [(0, 0)],
                    "push_out_by_volume": [(0, 0)],
                    "mix": {"enabled": False},
                },
            }}},
        ),
    )
    pipette_right.drop_tip()

    # Step 32:
    pipette_right.transfer_with_liquid_class(
        volume=200,
        source=[reservoir_3["A1"], reservoir_3["A2"], reservoir_3["A3"], reservoir_3["A4"], reservoir_3["A5"], reservoir_3["A6"], reservoir_3["A7"], reservoir_3["A8"], reservoir_3["A9"], reservoir_3["A10"], reservoir_3["A11"], reservoir_3["A12"]],
        dest=[well_plate_1["A1"], well_plate_1["A2"], well_plate_1["A3"], well_plate_1["A4"], well_plate_1["A5"], well_plate_1["A6"], well_plate_1["A7"], well_plate_1["A8"], well_plate_1["A9"], well_plate_1["A10"], well_plate_1["A11"], well_plate_1["A12"]],
        new_tip="always",
        trash_location=protocol.fixed_trash,
        group_wells=False,
        keep_last_tip=True,
        liquid_class=protocol.define_liquid_class(
            name="transfer_step_32",
            properties={"p300_multi_gen2": {"opentrons/opentrons_96_filtertiprack_200ul/1": {
                "aspirate": {
                    "aspirate_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 100)],
                    "pre_wet": False,
                    "correction_by_volume": [(0, 0)],
                    "delay": {"enabled": False},
                    "mix": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                    },
                },
                "dispense": {
                    "dispense_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 250)],
                    "delay": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                        "blowout": {"enabled": False},
                    },
                    "correction_by_volume": [(0, 0)],
                    "push_out_by_volume": [(0, 0)],
                    "mix": {"enabled": False},
                },
            }}},
        ),
    )
    pipette_right.drop_tip()

    # Step 33:
    pipette_right.transfer_with_liquid_class(
        volume=200,
        source=[reservoir_3["A1"], reservoir_3["A2"], reservoir_3["A3"], reservoir_3["A4"], reservoir_3["A5"], reservoir_3["A6"], reservoir_3["A7"], reservoir_3["A8"], reservoir_3["A9"], reservoir_3["A10"], reservoir_3["A11"], reservoir_3["A12"]],
        dest=[well_plate_1["A1"], well_plate_1["A2"], well_plate_1["A3"], well_plate_1["A4"], well_plate_1["A5"], well_plate_1["A6"], well_plate_1["A7"], well_plate_1["A8"], well_plate_1["A9"], well_plate_1["A10"], well_plate_1["A11"], well_plate_1["A12"]],
        new_tip="always",
        trash_location=protocol.fixed_trash,
        group_wells=False,
        keep_last_tip=True,
        liquid_class=protocol.define_liquid_class(
            name="transfer_step_33",
            properties={"p300_multi_gen2": {"opentrons/opentrons_96_filtertiprack_200ul/1": {
                "aspirate": {
                    "aspirate_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 100)],
                    "pre_wet": False,
                    "correction_by_volume": [(0, 0)],
                    "delay": {"enabled": False},
                    "mix": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                    },
                },
                "dispense": {
                    "dispense_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 250)],
                    "delay": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                        "blowout": {"enabled": False},
                    },
                    "correction_by_volume": [(0, 0)],
                    "push_out_by_volume": [(0, 0)],
                    "mix": {"enabled": False},
                },
            }}},
        ),
    )
    pipette_right.drop_tip()

    # Step 34:
    protocol.move_labware(tip_rack_7, protocol_api.OFF_DECK)

    # Step 35:
    protocol.move_labware(tip_rack_13, "4")

    # Step 36:
    pipette_right.transfer_with_liquid_class(
        volume=200,
        source=[reservoir_3["A1"], reservoir_3["A2"], reservoir_3["A3"], reservoir_3["A4"], reservoir_3["A5"], reservoir_3["A6"], reservoir_3["A7"], reservoir_3["A8"], reservoir_3["A9"], reservoir_3["A10"], reservoir_3["A11"], reservoir_3["A12"]],
        dest=[well_plate_1["A1"], well_plate_1["A2"], well_plate_1["A3"], well_plate_1["A4"], well_plate_1["A5"], well_plate_1["A6"], well_plate_1["A7"], well_plate_1["A8"], well_plate_1["A9"], well_plate_1["A10"], well_plate_1["A11"], well_plate_1["A12"]],
        new_tip="always",
        trash_location=protocol.fixed_trash,
        group_wells=False,
        keep_last_tip=True,
        liquid_class=protocol.define_liquid_class(
            name="transfer_step_36",
            properties={"p300_multi_gen2": {"opentrons/opentrons_96_filtertiprack_200ul/1": {
                "aspirate": {
                    "aspirate_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 100)],
                    "pre_wet": False,
                    "correction_by_volume": [(0, 0)],
                    "delay": {"enabled": False},
                    "mix": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                    },
                },
                "dispense": {
                    "dispense_position": {
                        "offset": {"x": 0, "y": 0, "z": 0},
                        "position_reference": "well-bottom",
                    },
                    "flow_rate_by_volume": [(0, 250)],
                    "delay": {"enabled": False},
                    "submerge": {
                        "delay": {"enabled": False},
                        "speed": 125,
                        "start_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                    },
                    "retract": {
                        "air_gap_by_volume": [(0, 0)],
                        "delay": {"enabled": False},
                        "end_position": {
                            "offset": {"x": 0, "y": 0, "z": 2},
                            "position_reference": "well-top",
                        },
                        "speed": 125,
                        "touch_tip": {"enabled": False},
                        "blowout": {"enabled": False},
                    },
                    "correction_by_volume": [(0, 0)],
                    "push_out_by_volume": [(0, 0)],
                    "mix": {"enabled": False},
                },
            }}},
        ),
    )
    pipette_right.drop_tip()

    # Step 37:
    protocol.pause("MIXXXXX")

    # Step 38:
    protocol.delay(seconds=120)

    # Step 39:
    protocol.pause("MIX AGAIN")

DESIGNER_APPLICATION = """{"robot":{"model":"OT-2 Standard"},"designerApplication":{"name":"opentrons/protocol-designer","version":"8.5.0","data":{"pipetteTiprackAssignments":{"aacb3a59-52c4-4c4d-836f-44ed7c15327b":["opentrons/opentrons_96_filtertiprack_200ul/1"]},"dismissedWarnings":{"form":[],"timeline":[]},"ingredients":{"0":{"displayName":"WN_solution","description":"Add EtOH previously.","displayColor":"#ffd600ff","liquidGroupId":"0","liquidClass":null},"1":{"displayName":"etOH_80%","description":"Prepare freshly 80% (v/v) EtOH","displayColor":"#9dffd8ff","liquidGroupId":"1","liquidClass":null},"2":{"displayName":"elution_buffer","description":"Modification: 50ul instead of 100ul to optimize DNA yield","displayColor":"#111fe4ff","liquidGroupId":"2","liquidClass":null}},"ingredLocations":{"05b83750-09a3-41c4-b1bd-849671123c05:opentrons/nest_12_reservoir_15ml/1":{"A1":{"1":{"volume":8800}},"A2":{"1":{"volume":8800}},"A3":{"1":{"volume":8800}},"A4":{"1":{"volume":8800}},"A5":{"1":{"volume":8800}},"A6":{"1":{"volume":8800}},"A7":{"1":{"volume":8800}},"A8":{"1":{"volume":8800}},"A9":{"1":{"volume":8800}},"A10":{"1":{"volume":8800}},"A11":{"1":{"volume":8800}},"A12":{"1":{"volume":8800}}},"60939c67-143a-4006-be03-4df87c0c8f51:opentrons/nest_12_reservoir_15ml/1":{"A1":{"1":{"volume":8800}},"A2":{"1":{"volume":8800}},"A3":{"1":{"volume":8800}},"A4":{"1":{"volume":8800}},"A5":{"1":{"volume":8800}},"A6":{"1":{"volume":8800}},"A7":{"1":{"volume":8800}},"A8":{"1":{"volume":8800}},"A9":{"1":{"volume":8800}},"A10":{"1":{"volume":8800}},"A11":{"1":{"volume":8800}},"A12":{"1":{"volume":8800}}},"4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2":{"A1":{"0":{"volume":1000}},"B1":{"0":{"volume":1000}},"C1":{"0":{"volume":1000}},"D1":{"0":{"volume":1000}},"E1":{"0":{"volume":1000}},"F1":{"0":{"volume":1000}},"G1":{"0":{"volume":1000}},"H1":{"0":{"volume":1000}},"A2":{"0":{"volume":1000}},"B2":{"0":{"volume":1000}},"C2":{"0":{"volume":1000}},"D2":{"0":{"volume":1000}},"E2":{"0":{"volume":1000}},"F2":{"0":{"volume":1000}},"G2":{"0":{"volume":1000}},"H2":{"0":{"volume":1000}},"A3":{"0":{"volume":1000}},"B3":{"0":{"volume":1000}},"C3":{"0":{"volume":1000}},"D3":{"0":{"volume":1000}},"E3":{"0":{"volume":1000}},"F3":{"0":{"volume":1000}},"G3":{"0":{"volume":1000}},"H3":{"0":{"volume":1000}},"A4":{"0":{"volume":1000}},"B4":{"0":{"volume":1000}},"C4":{"0":{"volume":1000}},"D4":{"0":{"volume":1000}},"E4":{"0":{"volume":1000}},"F4":{"0":{"volume":1000}},"G4":{"0":{"volume":1000}},"H4":{"0":{"volume":1000}},"A5":{"0":{"volume":1000}},"B5":{"0":{"volume":1000}},"C5":{"0":{"volume":1000}},"D5":{"0":{"volume":1000}},"E5":{"0":{"volume":1000}},"F5":{"0":{"volume":1000}},"G5":{"0":{"volume":1000}},"H5":{"0":{"volume":1000}},"A6":{"0":{"volume":1000}},"B6":{"0":{"volume":1000}},"C6":{"0":{"volume":1000}},"D6":{"0":{"volume":1000}},"E6":{"0":{"volume":1000}},"F6":{"0":{"volume":1000}},"G6":{"0":{"volume":1000}},"H6":{"0":{"volume":1000}},"A7":{"0":{"volume":1000}},"B7":{"0":{"volume":1000}},"C7":{"0":{"volume":1000}},"D7":{"0":{"volume":1000}},"E7":{"0":{"volume":1000}},"F7":{"0":{"volume":1000}},"G7":{"0":{"volume":1000}},"H7":{"0":{"volume":1000}},"A8":{"0":{"volume":1000}},"B8":{"0":{"volume":1000}},"C8":{"0":{"volume":1000}},"D8":{"0":{"volume":1000}},"E8":{"0":{"volume":1000}},"F8":{"0":{"volume":1000}},"G8":{"0":{"volume":1000}},"H8":{"0":{"volume":1000}},"A9":{"0":{"volume":1000}},"B9":{"0":{"volume":1000}},"C9":{"0":{"volume":1000}},"D9":{"0":{"volume":1000}},"E9":{"0":{"volume":1000}},"F9":{"0":{"volume":1000}},"G9":{"0":{"volume":1000}},"H9":{"0":{"volume":1000}},"A10":{"0":{"volume":1000}},"B10":{"0":{"volume":1000}},"C10":{"0":{"volume":1000}},"D10":{"0":{"volume":1000}},"E10":{"0":{"volume":1000}},"F10":{"0":{"volume":1000}},"G10":{"0":{"volume":1000}},"H10":{"0":{"volume":1000}},"A11":{"0":{"volume":1000}},"B11":{"0":{"volume":1000}},"C11":{"0":{"volume":1000}},"D11":{"0":{"volume":1000}},"E11":{"0":{"volume":1000}},"F11":{"0":{"volume":1000}},"G11":{"0":{"volume":1000}},"H11":{"0":{"volume":1000}},"A12":{"0":{"volume":1000}},"B12":{"0":{"volume":1000}},"C12":{"0":{"volume":1000}},"D12":{"0":{"volume":1000}},"E12":{"0":{"volume":1000}},"F12":{"0":{"volume":1000}},"G12":{"0":{"volume":1000}},"H12":{"0":{"volume":1000}}}},"savedStepForms":{"__INITIAL_DECK_SETUP_STEP__":{"labwareLocationUpdate":{"0fac8ce0-5c68-448d-a009-4581e6b2bf3a:opentrons/nest_1_reservoir_195ml/2":"9","05b83750-09a3-41c4-b1bd-849671123c05:opentrons/nest_12_reservoir_15ml/1":"2","60939c67-143a-4006-be03-4df87c0c8f51:opentrons/nest_12_reservoir_15ml/1":"3","4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2":"67ebfe28-74de-44b0-a3ba-df207257764b:magneticModuleType","098d1e18-ac67-4d3f-9953-8193100f3032:opentrons/opentrons_96_filtertiprack_200ul/1":"4","5acf56ed-0866-4bfd-ac62-b3cf2ea43643:opentrons/opentrons_96_filtertiprack_200ul/1":"5","2083a99a-1bef-4058-9dab-bb8b1c5e7193:opentrons/opentrons_96_filtertiprack_200ul/1":"7","3207e71a-4d8b-41af-9722-7eecb0ab63ff:opentrons/opentrons_96_filtertiprack_200ul/1":"8","75993a1f-aaea-4f23-855c-0df3aaf0548d:opentrons/opentrons_96_filtertiprack_200ul/1":"10","e1775a47-5541-47be-b355-23060686f4ec:opentrons/opentrons_96_filtertiprack_200ul/1":"11","dbf6f265-080e-44cd-ac2e-badebbda965d:opentrons/opentrons_96_filtertiprack_200ul/1":"offDeck","a33d8ebc-15e6-4b26-8ac7-b43426260159:opentrons/opentrons_96_filtertiprack_200ul/1":"offDeck","f63139ca-de6c-4359-989d-9ae20f7b986e:opentrons/opentrons_96_filtertiprack_200ul/1":"offDeck","d6efb706-97d0-4036-97c0-0a217f0ef832:opentrons/opentrons_96_filtertiprack_200ul/1":"offDeck","f10f9790-e910-47a7-8a64-a64c400a14dd:opentrons/opentrons_96_filtertiprack_200ul/1":"offDeck","7bbf20bc-da2a-4c20-a46e-0c22d0585909:opentrons/opentrons_96_filtertiprack_200ul/1":"offDeck","33c5bee3-7687-46ad-bc91-8eacf2730958:opentrons/opentrons_96_filtertiprack_200ul/1":"offDeck"},"moduleLocationUpdate":{"67ebfe28-74de-44b0-a3ba-df207257764b:magneticModuleType":"6"},"pipetteLocationUpdate":{"aacb3a59-52c4-4c4d-836f-44ed7c15327b":"right"},"trashBinLocationUpdate":{"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin":"cutout12"},"wasteChuteLocationUpdate":{},"stagingAreaLocationUpdate":{},"gripperLocationUpdate":{},"stepType":"manualIntervention","id":"__INITIAL_DECK_SETUP_STEP__"},"496e8f80-c6ad-4e7a-aa20-f22183f2e804":{"engageHeight":"4","magnetAction":"engage","moduleId":"67ebfe28-74de-44b0-a3ba-df207257764b:magneticModuleType","id":"496e8f80-c6ad-4e7a-aa20-f22183f2e804","stepType":"magnet","stepName":"magnet","stepDetails":""},"dfdbd43e-82c8-4e39-819a-c188b8ebce98":{"moduleId":null,"pauseAction":"untilTime","pauseMessage":"","pauseTemperature":null,"pauseTime":"00:05:00","id":"dfdbd43e-82c8-4e39-819a-c188b8ebce98","stepType":"pause","stepName":"pause","stepDetails":""},"25840860-df5f-4266-b72b-8e41eeebe86e":{"aspirate_airGap_checkbox":false,"aspirate_airGap_volume":"20","aspirate_delay_checkbox":false,"aspirate_delay_seconds":"1","aspirate_flowRate":40,"aspirate_labware":"4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2","aspirate_mix_checkbox":false,"aspirate_mix_times":null,"aspirate_mix_volume":null,"aspirate_mmFromBottom":null,"aspirate_position_reference":"well-bottom","aspirate_retract_delay_seconds":0,"aspirate_retract_mmFromBottom":2,"aspirate_retract_speed":125,"aspirate_retract_x_position":null,"aspirate_retract_y_position":null,"aspirate_retract_position_reference":"well-top","aspirate_submerge_delay_seconds":0,"aspirate_submerge_speed":125,"aspirate_submerge_mmFromBottom":2,"aspirate_submerge_x_position":null,"aspirate_submerge_y_position":null,"aspirate_submerge_position_reference":"well-top","aspirate_touchTip_checkbox":false,"aspirate_touchTip_mmFromTop":null,"aspirate_touchTip_speed":400,"aspirate_touchTip_mmFromEdge":0,"aspirate_wellOrder_first":"t2b","aspirate_wellOrder_second":"l2r","aspirate_wells_grouped":false,"aspirate_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"aspirate_x_position":0,"aspirate_y_position":0,"blowout_checkbox":true,"blowout_flowRate":94,"blowout_location":"dest_well","changeTip":"perSource","conditioning_checkbox":false,"conditioning_volume":null,"dispense_airGap_checkbox":true,"dispense_airGap_volume":"20","dispense_delay_checkbox":false,"dispense_delay_seconds":"1","dispense_flowRate":85,"dispense_labware":"0fac8ce0-5c68-448d-a009-4581e6b2bf3a:opentrons/nest_1_reservoir_195ml/2","dispense_mix_checkbox":false,"dispense_mix_times":null,"dispense_mix_volume":null,"dispense_mmFromBottom":15,"dispense_position_reference":"well-bottom","dispense_retract_delay_seconds":0,"dispense_retract_mmFromBottom":2,"dispense_retract_speed":125,"dispense_retract_x_position":null,"dispense_retract_y_position":null,"dispense_retract_position_reference":"well-top","dispense_submerge_delay_seconds":0,"dispense_submerge_speed":125,"dispense_submerge_mmFromBottom":2,"dispense_submerge_x_position":null,"dispense_submerge_y_position":null,"dispense_submerge_position_reference":"well-top","dispense_touchTip_checkbox":false,"dispense_touchTip_mmFromTop":null,"dispense_touchTip_speed":400,"dispense_touchTip_mmFromEdge":0,"dispense_wellOrder_first":"t2b","dispense_wellOrder_second":"l2r","dispense_wells":["A1"],"dispense_x_position":0,"dispense_y_position":0,"disposalVolume_checkbox":true,"disposalVolume_volume":null,"dropTip_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","liquidClassesSupported":false,"liquidClass":"none","nozzles":null,"path":"single","pipette":"aacb3a59-52c4-4c4d-836f-44ed7c15327b","preWetTip":false,"pushOut_checkbox":false,"pushOut_volume":0,"tipRack":"opentrons/opentrons_96_filtertiprack_200ul/1","volume":"1000","stepType":"moveLiquid","stepName":"transfer","stepDetails":"","id":"25840860-df5f-4266-b72b-8e41eeebe86e","dispense_touchTip_mmfromTop":null},"2df0aca7-656f-4df9-989e-a5fd29538d81":{"engageHeight":"4","magnetAction":"disengage","moduleId":"67ebfe28-74de-44b0-a3ba-df207257764b:magneticModuleType","id":"2df0aca7-656f-4df9-989e-a5fd29538d81","stepType":"magnet","stepName":"magnet","stepDetails":""},"f77427f6-5708-42d1-b0d6-68a9734e1e93":{"aspirate_airGap_checkbox":false,"aspirate_airGap_volume":null,"aspirate_delay_checkbox":false,"aspirate_delay_seconds":"1","aspirate_flowRate":94,"aspirate_labware":"05b83750-09a3-41c4-b1bd-849671123c05:opentrons/nest_12_reservoir_15ml/1","aspirate_mix_checkbox":false,"aspirate_mix_times":null,"aspirate_mix_volume":null,"aspirate_mmFromBottom":null,"aspirate_position_reference":"well-bottom","aspirate_retract_delay_seconds":0,"aspirate_retract_mmFromBottom":2,"aspirate_retract_speed":125,"aspirate_retract_x_position":null,"aspirate_retract_y_position":null,"aspirate_retract_position_reference":"well-top","aspirate_submerge_delay_seconds":0,"aspirate_submerge_speed":125,"aspirate_submerge_mmFromBottom":2,"aspirate_submerge_x_position":null,"aspirate_submerge_y_position":null,"aspirate_submerge_position_reference":"well-top","aspirate_touchTip_checkbox":false,"aspirate_touchTip_mmFromTop":null,"aspirate_touchTip_speed":400,"aspirate_touchTip_mmFromEdge":0,"aspirate_wellOrder_first":"t2b","aspirate_wellOrder_second":"l2r","aspirate_wells_grouped":false,"aspirate_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"aspirate_x_position":0,"aspirate_y_position":0,"blowout_checkbox":false,"blowout_flowRate":94,"blowout_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","changeTip":"always","conditioning_checkbox":false,"conditioning_volume":null,"dispense_airGap_checkbox":false,"dispense_airGap_volume":null,"dispense_delay_checkbox":false,"dispense_delay_seconds":"1","dispense_flowRate":250,"dispense_labware":"4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2","dispense_mix_checkbox":false,"dispense_mix_times":"5","dispense_mix_volume":"180","dispense_mmFromBottom":null,"dispense_position_reference":"well-bottom","dispense_retract_delay_seconds":0,"dispense_retract_mmFromBottom":2,"dispense_retract_speed":125,"dispense_retract_x_position":null,"dispense_retract_y_position":null,"dispense_retract_position_reference":"well-top","dispense_submerge_delay_seconds":0,"dispense_submerge_speed":125,"dispense_submerge_mmFromBottom":2,"dispense_submerge_x_position":null,"dispense_submerge_y_position":null,"dispense_submerge_position_reference":"well-top","dispense_touchTip_checkbox":false,"dispense_touchTip_mmFromTop":null,"dispense_touchTip_speed":400,"dispense_touchTip_mmFromEdge":0,"dispense_wellOrder_first":"t2b","dispense_wellOrder_second":"l2r","dispense_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"dispense_x_position":0,"dispense_y_position":0,"disposalVolume_checkbox":true,"disposalVolume_volume":null,"dropTip_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","liquidClassesSupported":false,"liquidClass":"none","nozzles":null,"path":"single","pipette":"aacb3a59-52c4-4c4d-836f-44ed7c15327b","preWetTip":false,"pushOut_checkbox":false,"pushOut_volume":0,"tipRack":"opentrons/opentrons_96_filtertiprack_200ul/1","volume":"200","stepType":"moveLiquid","stepName":"Transfer 1 etOH","stepDetails":"","id":"f77427f6-5708-42d1-b0d6-68a9734e1e93","dispense_touchTip_mmfromTop":null},"363fefbb-7bbc-4cfb-b332-02665cbbf311":{"aspirate_airGap_checkbox":false,"aspirate_airGap_volume":null,"aspirate_delay_checkbox":false,"aspirate_delay_seconds":"1","aspirate_flowRate":94,"aspirate_labware":"05b83750-09a3-41c4-b1bd-849671123c05:opentrons/nest_12_reservoir_15ml/1","aspirate_mix_checkbox":false,"aspirate_mix_times":null,"aspirate_mix_volume":null,"aspirate_mmFromBottom":null,"aspirate_position_reference":"well-bottom","aspirate_retract_delay_seconds":0,"aspirate_retract_mmFromBottom":2,"aspirate_retract_speed":125,"aspirate_retract_x_position":null,"aspirate_retract_y_position":null,"aspirate_retract_position_reference":"well-top","aspirate_submerge_delay_seconds":0,"aspirate_submerge_speed":125,"aspirate_submerge_mmFromBottom":2,"aspirate_submerge_x_position":null,"aspirate_submerge_y_position":null,"aspirate_submerge_position_reference":"well-top","aspirate_touchTip_checkbox":false,"aspirate_touchTip_mmFromTop":null,"aspirate_touchTip_speed":400,"aspirate_touchTip_mmFromEdge":0,"aspirate_wellOrder_first":"t2b","aspirate_wellOrder_second":"l2r","aspirate_wells_grouped":false,"aspirate_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"aspirate_x_position":0,"aspirate_y_position":0,"blowout_checkbox":false,"blowout_flowRate":94,"blowout_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","changeTip":"always","conditioning_checkbox":false,"conditioning_volume":null,"dispense_airGap_checkbox":false,"dispense_airGap_volume":null,"dispense_delay_checkbox":false,"dispense_delay_seconds":"1","dispense_flowRate":250,"dispense_labware":"4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2","dispense_mix_checkbox":false,"dispense_mix_times":"5","dispense_mix_volume":"180","dispense_mmFromBottom":null,"dispense_position_reference":"well-bottom","dispense_retract_delay_seconds":0,"dispense_retract_mmFromBottom":2,"dispense_retract_speed":125,"dispense_retract_x_position":null,"dispense_retract_y_position":null,"dispense_retract_position_reference":"well-top","dispense_submerge_delay_seconds":0,"dispense_submerge_speed":125,"dispense_submerge_mmFromBottom":2,"dispense_submerge_x_position":null,"dispense_submerge_y_position":null,"dispense_submerge_position_reference":"well-top","dispense_touchTip_checkbox":false,"dispense_touchTip_mmFromTop":null,"dispense_touchTip_speed":400,"dispense_touchTip_mmFromEdge":0,"dispense_wellOrder_first":"t2b","dispense_wellOrder_second":"l2r","dispense_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"dispense_x_position":0,"dispense_y_position":0,"disposalVolume_checkbox":true,"disposalVolume_volume":null,"dropTip_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","liquidClassesSupported":false,"liquidClass":"none","nozzles":null,"path":"single","pipette":"aacb3a59-52c4-4c4d-836f-44ed7c15327b","preWetTip":false,"pushOut_checkbox":false,"pushOut_volume":0,"tipRack":"opentrons/opentrons_96_filtertiprack_200ul/1","volume":"200","stepType":"moveLiquid","stepName":"Transfer 1 etOH","stepDetails":"","id":"363fefbb-7bbc-4cfb-b332-02665cbbf311","dispense_touchTip_mmfromTop":null},"50abc39a-4266-42d1-aecc-24c8b59e3ff5":{"aspirate_airGap_checkbox":false,"aspirate_airGap_volume":null,"aspirate_delay_checkbox":false,"aspirate_delay_seconds":"1","aspirate_flowRate":94,"aspirate_labware":"05b83750-09a3-41c4-b1bd-849671123c05:opentrons/nest_12_reservoir_15ml/1","aspirate_mix_checkbox":false,"aspirate_mix_times":null,"aspirate_mix_volume":null,"aspirate_mmFromBottom":null,"aspirate_position_reference":"well-bottom","aspirate_retract_delay_seconds":0,"aspirate_retract_mmFromBottom":2,"aspirate_retract_speed":125,"aspirate_retract_x_position":null,"aspirate_retract_y_position":null,"aspirate_retract_position_reference":"well-top","aspirate_submerge_delay_seconds":0,"aspirate_submerge_speed":125,"aspirate_submerge_mmFromBottom":2,"aspirate_submerge_x_position":null,"aspirate_submerge_y_position":null,"aspirate_submerge_position_reference":"well-top","aspirate_touchTip_checkbox":false,"aspirate_touchTip_mmFromTop":null,"aspirate_touchTip_speed":400,"aspirate_touchTip_mmFromEdge":0,"aspirate_wellOrder_first":"t2b","aspirate_wellOrder_second":"l2r","aspirate_wells_grouped":false,"aspirate_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"aspirate_x_position":0,"aspirate_y_position":0,"blowout_checkbox":false,"blowout_flowRate":94,"blowout_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","changeTip":"always","conditioning_checkbox":false,"conditioning_volume":null,"dispense_airGap_checkbox":false,"dispense_airGap_volume":null,"dispense_delay_checkbox":false,"dispense_delay_seconds":"1","dispense_flowRate":250,"dispense_labware":"4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2","dispense_mix_checkbox":false,"dispense_mix_times":"5","dispense_mix_volume":"180","dispense_mmFromBottom":null,"dispense_position_reference":"well-bottom","dispense_retract_delay_seconds":0,"dispense_retract_mmFromBottom":2,"dispense_retract_speed":125,"dispense_retract_x_position":null,"dispense_retract_y_position":null,"dispense_retract_position_reference":"well-top","dispense_submerge_delay_seconds":0,"dispense_submerge_speed":125,"dispense_submerge_mmFromBottom":2,"dispense_submerge_x_position":null,"dispense_submerge_y_position":null,"dispense_submerge_position_reference":"well-top","dispense_touchTip_checkbox":false,"dispense_touchTip_mmFromTop":null,"dispense_touchTip_speed":400,"dispense_touchTip_mmFromEdge":0,"dispense_wellOrder_first":"t2b","dispense_wellOrder_second":"l2r","dispense_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"dispense_x_position":0,"dispense_y_position":0,"disposalVolume_checkbox":true,"disposalVolume_volume":null,"dropTip_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","liquidClassesSupported":false,"liquidClass":"none","nozzles":null,"path":"single","pipette":"aacb3a59-52c4-4c4d-836f-44ed7c15327b","preWetTip":false,"pushOut_checkbox":false,"pushOut_volume":0,"tipRack":"opentrons/opentrons_96_filtertiprack_200ul/1","volume":"200","stepType":"moveLiquid","stepName":"Transfer 1 etOH","stepDetails":"","id":"50abc39a-4266-42d1-aecc-24c8b59e3ff5","dispense_touchTip_mmfromTop":null},"ca31245f-4839-4052-a404-b56b824a5725":{"aspirate_airGap_checkbox":false,"aspirate_airGap_volume":null,"aspirate_delay_checkbox":false,"aspirate_delay_seconds":"1","aspirate_flowRate":94,"aspirate_labware":"05b83750-09a3-41c4-b1bd-849671123c05:opentrons/nest_12_reservoir_15ml/1","aspirate_mix_checkbox":false,"aspirate_mix_times":null,"aspirate_mix_volume":null,"aspirate_mmFromBottom":null,"aspirate_position_reference":"well-bottom","aspirate_retract_delay_seconds":0,"aspirate_retract_mmFromBottom":2,"aspirate_retract_speed":125,"aspirate_retract_x_position":null,"aspirate_retract_y_position":null,"aspirate_retract_position_reference":"well-top","aspirate_submerge_delay_seconds":0,"aspirate_submerge_speed":125,"aspirate_submerge_mmFromBottom":2,"aspirate_submerge_x_position":null,"aspirate_submerge_y_position":null,"aspirate_submerge_position_reference":"well-top","aspirate_touchTip_checkbox":false,"aspirate_touchTip_mmFromTop":null,"aspirate_touchTip_speed":400,"aspirate_touchTip_mmFromEdge":0,"aspirate_wellOrder_first":"t2b","aspirate_wellOrder_second":"l2r","aspirate_wells_grouped":false,"aspirate_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"aspirate_x_position":0,"aspirate_y_position":0,"blowout_checkbox":false,"blowout_flowRate":94,"blowout_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","changeTip":"always","conditioning_checkbox":false,"conditioning_volume":null,"dispense_airGap_checkbox":false,"dispense_airGap_volume":null,"dispense_delay_checkbox":false,"dispense_delay_seconds":"1","dispense_flowRate":250,"dispense_labware":"4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2","dispense_mix_checkbox":false,"dispense_mix_times":"5","dispense_mix_volume":"180","dispense_mmFromBottom":null,"dispense_position_reference":"well-bottom","dispense_retract_delay_seconds":0,"dispense_retract_mmFromBottom":2,"dispense_retract_speed":125,"dispense_retract_x_position":null,"dispense_retract_y_position":null,"dispense_retract_position_reference":"well-top","dispense_submerge_delay_seconds":0,"dispense_submerge_speed":125,"dispense_submerge_mmFromBottom":2,"dispense_submerge_x_position":null,"dispense_submerge_y_position":null,"dispense_submerge_position_reference":"well-top","dispense_touchTip_checkbox":false,"dispense_touchTip_mmFromTop":null,"dispense_touchTip_speed":400,"dispense_touchTip_mmFromEdge":0,"dispense_wellOrder_first":"t2b","dispense_wellOrder_second":"l2r","dispense_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"dispense_x_position":0,"dispense_y_position":0,"disposalVolume_checkbox":true,"disposalVolume_volume":null,"dropTip_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","liquidClassesSupported":false,"liquidClass":"none","nozzles":null,"path":"single","pipette":"aacb3a59-52c4-4c4d-836f-44ed7c15327b","preWetTip":false,"pushOut_checkbox":false,"pushOut_volume":0,"tipRack":"opentrons/opentrons_96_filtertiprack_200ul/1","volume":"200","stepType":"moveLiquid","stepName":"Transfer 1 etOH","stepDetails":"","id":"ca31245f-4839-4052-a404-b56b824a5725","dispense_touchTip_mmfromTop":null},"d39e827d-a3ca-4efa-8b7a-2c68af12012c":{"aspirate_airGap_checkbox":false,"aspirate_airGap_volume":null,"aspirate_delay_checkbox":false,"aspirate_delay_seconds":"1","aspirate_flowRate":94,"aspirate_labware":"05b83750-09a3-41c4-b1bd-849671123c05:opentrons/nest_12_reservoir_15ml/1","aspirate_mix_checkbox":false,"aspirate_mix_times":null,"aspirate_mix_volume":null,"aspirate_mmFromBottom":null,"aspirate_position_reference":"well-bottom","aspirate_retract_delay_seconds":0,"aspirate_retract_mmFromBottom":2,"aspirate_retract_speed":125,"aspirate_retract_x_position":null,"aspirate_retract_y_position":null,"aspirate_retract_position_reference":"well-top","aspirate_submerge_delay_seconds":0,"aspirate_submerge_speed":125,"aspirate_submerge_mmFromBottom":2,"aspirate_submerge_x_position":null,"aspirate_submerge_y_position":null,"aspirate_submerge_position_reference":"well-top","aspirate_touchTip_checkbox":false,"aspirate_touchTip_mmFromTop":null,"aspirate_touchTip_speed":400,"aspirate_touchTip_mmFromEdge":0,"aspirate_wellOrder_first":"t2b","aspirate_wellOrder_second":"l2r","aspirate_wells_grouped":false,"aspirate_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"aspirate_x_position":0,"aspirate_y_position":0,"blowout_checkbox":false,"blowout_flowRate":94,"blowout_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","changeTip":"always","conditioning_checkbox":false,"conditioning_volume":null,"dispense_airGap_checkbox":false,"dispense_airGap_volume":null,"dispense_delay_checkbox":false,"dispense_delay_seconds":"1","dispense_flowRate":250,"dispense_labware":"4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2","dispense_mix_checkbox":false,"dispense_mix_times":"5","dispense_mix_volume":"180","dispense_mmFromBottom":null,"dispense_position_reference":"well-bottom","dispense_retract_delay_seconds":0,"dispense_retract_mmFromBottom":2,"dispense_retract_speed":125,"dispense_retract_x_position":null,"dispense_retract_y_position":null,"dispense_retract_position_reference":"well-top","dispense_submerge_delay_seconds":0,"dispense_submerge_speed":125,"dispense_submerge_mmFromBottom":2,"dispense_submerge_x_position":null,"dispense_submerge_y_position":null,"dispense_submerge_position_reference":"well-top","dispense_touchTip_checkbox":false,"dispense_touchTip_mmFromTop":null,"dispense_touchTip_speed":400,"dispense_touchTip_mmFromEdge":0,"dispense_wellOrder_first":"t2b","dispense_wellOrder_second":"l2r","dispense_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"dispense_x_position":0,"dispense_y_position":0,"disposalVolume_checkbox":true,"disposalVolume_volume":null,"dropTip_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","liquidClassesSupported":false,"liquidClass":"none","nozzles":null,"path":"single","pipette":"aacb3a59-52c4-4c4d-836f-44ed7c15327b","preWetTip":false,"pushOut_checkbox":false,"pushOut_volume":0,"tipRack":"opentrons/opentrons_96_filtertiprack_200ul/1","volume":"200","stepType":"moveLiquid","stepName":"Transfer 1 etOH","stepDetails":"","id":"d39e827d-a3ca-4efa-8b7a-2c68af12012c","dispense_touchTip_mmfromTop":null},"84fff37f-e8e8-4aed-a4bb-fa83fd484a5d":{"moduleId":null,"pauseAction":"untilResume","pauseMessage":"MIXXXX","pauseTemperature":null,"pauseTime":null,"id":"84fff37f-e8e8-4aed-a4bb-fa83fd484a5d","stepType":"pause","stepName":"pause","stepDetails":""},"1c07525b-6889-4085-b1e6-976ff8847504":{"aspirate_delay_checkbox":false,"aspirate_delay_seconds":"1","aspirate_flowRate":250,"blowout_checkbox":true,"blowout_flowRate":94,"blowout_location":"dest_well","blowout_z_offset":0,"changeTip":"always","dispense_delay_checkbox":false,"dispense_delay_seconds":"1","dispense_flowRate":250,"dropTip_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","labware":"4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2","liquidClassesSupported":false,"liquidClass":"none","mix_mmFromBottom":1,"mix_touchTip_checkbox":false,"mix_touchTip_mmFromTop":null,"mix_wellOrder_first":"t2b","mix_wellOrder_second":"l2r","mix_position_reference":"well-bottom","mix_x_position":0,"mix_y_position":0,"nozzles":null,"pipette":"aacb3a59-52c4-4c4d-836f-44ed7c15327b","pushOut_checkbox":false,"pushOut_volume":0,"times":"5","tipRack":"opentrons/opentrons_96_filtertiprack_200ul/1","volume":"200","wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"stepType":"mix","stepName":"mix","stepDetails":"","id":"1c07525b-6889-4085-b1e6-976ff8847504"},"54284f24-859c-4fb3-aa87-50abddf34745":{"engageHeight":"4","magnetAction":"engage","moduleId":"67ebfe28-74de-44b0-a3ba-df207257764b:magneticModuleType","id":"54284f24-859c-4fb3-aa87-50abddf34745","stepType":"magnet","stepName":"magnet","stepDetails":""},"1273a668-952e-40fb-9c5a-e2f4d428fbdb":{"moduleId":null,"pauseAction":"untilTime","pauseMessage":"","pauseTemperature":null,"pauseTime":"00:04:00","id":"1273a668-952e-40fb-9c5a-e2f4d428fbdb","stepType":"pause","stepName":"pause","stepDetails":""},"2531f974-4ad1-4fbf-8fca-6ea22c700c97":{"moduleId":null,"pauseAction":"untilResume","pauseMessage":"Change wash trash (slot 9)","pauseTemperature":null,"pauseTime":null,"id":"2531f974-4ad1-4fbf-8fca-6ea22c700c97","stepType":"pause","stepName":"pause","stepDetails":""},"920cb844-413a-42d7-a14b-cfdaa948e76e":{"aspirate_airGap_checkbox":true,"aspirate_airGap_volume":"20","aspirate_delay_checkbox":false,"aspirate_delay_seconds":"1","aspirate_flowRate":40,"aspirate_labware":"4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2","aspirate_mix_checkbox":false,"aspirate_mix_times":null,"aspirate_mix_volume":null,"aspirate_mmFromBottom":null,"aspirate_position_reference":"well-bottom","aspirate_retract_delay_seconds":0,"aspirate_retract_mmFromBottom":2,"aspirate_retract_speed":125,"aspirate_retract_x_position":null,"aspirate_retract_y_position":null,"aspirate_retract_position_reference":"well-top","aspirate_submerge_delay_seconds":0,"aspirate_submerge_speed":125,"aspirate_submerge_mmFromBottom":2,"aspirate_submerge_x_position":null,"aspirate_submerge_y_position":null,"aspirate_submerge_position_reference":"well-top","aspirate_touchTip_checkbox":false,"aspirate_touchTip_mmFromTop":null,"aspirate_touchTip_speed":400,"aspirate_touchTip_mmFromEdge":0,"aspirate_wellOrder_first":"t2b","aspirate_wellOrder_second":"l2r","aspirate_wells_grouped":false,"aspirate_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"aspirate_x_position":0,"aspirate_y_position":0,"blowout_checkbox":false,"blowout_flowRate":94,"blowout_location":"dest_well","changeTip":"perSource","conditioning_checkbox":false,"conditioning_volume":null,"dispense_airGap_checkbox":false,"dispense_airGap_volume":null,"dispense_delay_checkbox":false,"dispense_delay_seconds":"1","dispense_flowRate":70,"dispense_labware":"0fac8ce0-5c68-448d-a009-4581e6b2bf3a:opentrons/nest_1_reservoir_195ml/2","dispense_mix_checkbox":false,"dispense_mix_times":"5","dispense_mix_volume":"180","dispense_mmFromBottom":18,"dispense_position_reference":"well-bottom","dispense_retract_delay_seconds":0,"dispense_retract_mmFromBottom":2,"dispense_retract_speed":125,"dispense_retract_x_position":null,"dispense_retract_y_position":null,"dispense_retract_position_reference":"well-top","dispense_submerge_delay_seconds":0,"dispense_submerge_speed":125,"dispense_submerge_mmFromBottom":2,"dispense_submerge_x_position":null,"dispense_submerge_y_position":null,"dispense_submerge_position_reference":"well-top","dispense_touchTip_checkbox":false,"dispense_touchTip_mmFromTop":null,"dispense_touchTip_speed":400,"dispense_touchTip_mmFromEdge":0,"dispense_wellOrder_first":"t2b","dispense_wellOrder_second":"l2r","dispense_wells":["A1"],"dispense_x_position":0,"dispense_y_position":0,"disposalVolume_checkbox":true,"disposalVolume_volume":null,"dropTip_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","liquidClassesSupported":false,"liquidClass":"none","nozzles":null,"path":"single","pipette":"aacb3a59-52c4-4c4d-836f-44ed7c15327b","preWetTip":false,"pushOut_checkbox":false,"pushOut_volume":0,"tipRack":"opentrons/opentrons_96_filtertiprack_200ul/1","volume":"1000","stepType":"moveLiquid","stepName":"Transfer ","stepDetails":"","id":"920cb844-413a-42d7-a14b-cfdaa948e76e","dispense_touchTip_mmfromTop":null},"391723e8-5508-4ce1-912e-9141a49547da":{"engageHeight":"4","magnetAction":"disengage","moduleId":"67ebfe28-74de-44b0-a3ba-df207257764b:magneticModuleType","id":"391723e8-5508-4ce1-912e-9141a49547da","stepType":"magnet","stepName":"magnet","stepDetails":""},"988c7aee-ffd1-4030-bc77-2d621645217b":{"aspirate_airGap_checkbox":false,"aspirate_airGap_volume":null,"aspirate_delay_checkbox":false,"aspirate_delay_seconds":"1","aspirate_flowRate":100,"aspirate_labware":"60939c67-143a-4006-be03-4df87c0c8f51:opentrons/nest_12_reservoir_15ml/1","aspirate_mix_checkbox":false,"aspirate_mix_times":null,"aspirate_mix_volume":null,"aspirate_mmFromBottom":null,"aspirate_position_reference":"well-bottom","aspirate_retract_delay_seconds":0,"aspirate_retract_mmFromBottom":2,"aspirate_retract_speed":125,"aspirate_retract_x_position":null,"aspirate_retract_y_position":null,"aspirate_retract_position_reference":"well-top","aspirate_submerge_delay_seconds":0,"aspirate_submerge_speed":125,"aspirate_submerge_mmFromBottom":2,"aspirate_submerge_x_position":null,"aspirate_submerge_y_position":null,"aspirate_submerge_position_reference":"well-top","aspirate_touchTip_checkbox":false,"aspirate_touchTip_mmFromTop":null,"aspirate_touchTip_speed":400,"aspirate_touchTip_mmFromEdge":0,"aspirate_wellOrder_first":"t2b","aspirate_wellOrder_second":"l2r","aspirate_wells_grouped":false,"aspirate_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"aspirate_x_position":0,"aspirate_y_position":0,"blowout_checkbox":false,"blowout_flowRate":94,"blowout_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","changeTip":"always","conditioning_checkbox":false,"conditioning_volume":null,"dispense_airGap_checkbox":false,"dispense_airGap_volume":null,"dispense_delay_checkbox":false,"dispense_delay_seconds":"1","dispense_flowRate":250,"dispense_labware":"4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2","dispense_mix_checkbox":false,"dispense_mix_times":"5","dispense_mix_volume":"180","dispense_mmFromBottom":null,"dispense_position_reference":"well-bottom","dispense_retract_delay_seconds":0,"dispense_retract_mmFromBottom":2,"dispense_retract_speed":125,"dispense_retract_x_position":null,"dispense_retract_y_position":null,"dispense_retract_position_reference":"well-top","dispense_submerge_delay_seconds":0,"dispense_submerge_speed":125,"dispense_submerge_mmFromBottom":2,"dispense_submerge_x_position":null,"dispense_submerge_y_position":null,"dispense_submerge_position_reference":"well-top","dispense_touchTip_checkbox":false,"dispense_touchTip_mmFromTop":null,"dispense_touchTip_speed":400,"dispense_touchTip_mmFromEdge":0,"dispense_wellOrder_first":"t2b","dispense_wellOrder_second":"l2r","dispense_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"dispense_x_position":0,"dispense_y_position":0,"disposalVolume_checkbox":true,"disposalVolume_volume":null,"dropTip_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","liquidClassesSupported":false,"liquidClass":"none","nozzles":null,"path":"single","pipette":"aacb3a59-52c4-4c4d-836f-44ed7c15327b","preWetTip":false,"pushOut_checkbox":false,"pushOut_volume":0,"tipRack":"opentrons/opentrons_96_filtertiprack_200ul/1","volume":"200","stepType":"moveLiquid","stepName":"Transfer 2 etOH","stepDetails":"","id":"988c7aee-ffd1-4030-bc77-2d621645217b","dispense_touchTip_mmfromTop":null},"96201c17-7966-4272-8934-991d738e5a2e":{"aspirate_airGap_checkbox":false,"aspirate_airGap_volume":null,"aspirate_delay_checkbox":false,"aspirate_delay_seconds":"1","aspirate_flowRate":100,"aspirate_labware":"60939c67-143a-4006-be03-4df87c0c8f51:opentrons/nest_12_reservoir_15ml/1","aspirate_mix_checkbox":false,"aspirate_mix_times":null,"aspirate_mix_volume":null,"aspirate_mmFromBottom":null,"aspirate_position_reference":"well-bottom","aspirate_retract_delay_seconds":0,"aspirate_retract_mmFromBottom":2,"aspirate_retract_speed":125,"aspirate_retract_x_position":null,"aspirate_retract_y_position":null,"aspirate_retract_position_reference":"well-top","aspirate_submerge_delay_seconds":0,"aspirate_submerge_speed":125,"aspirate_submerge_mmFromBottom":2,"aspirate_submerge_x_position":null,"aspirate_submerge_y_position":null,"aspirate_submerge_position_reference":"well-top","aspirate_touchTip_checkbox":false,"aspirate_touchTip_mmFromTop":null,"aspirate_touchTip_speed":400,"aspirate_touchTip_mmFromEdge":0,"aspirate_wellOrder_first":"t2b","aspirate_wellOrder_second":"l2r","aspirate_wells_grouped":false,"aspirate_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"aspirate_x_position":0,"aspirate_y_position":0,"blowout_checkbox":false,"blowout_flowRate":94,"blowout_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","changeTip":"always","conditioning_checkbox":false,"conditioning_volume":null,"dispense_airGap_checkbox":false,"dispense_airGap_volume":null,"dispense_delay_checkbox":false,"dispense_delay_seconds":"1","dispense_flowRate":250,"dispense_labware":"4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2","dispense_mix_checkbox":false,"dispense_mix_times":"5","dispense_mix_volume":"180","dispense_mmFromBottom":null,"dispense_position_reference":"well-bottom","dispense_retract_delay_seconds":0,"dispense_retract_mmFromBottom":2,"dispense_retract_speed":125,"dispense_retract_x_position":null,"dispense_retract_y_position":null,"dispense_retract_position_reference":"well-top","dispense_submerge_delay_seconds":0,"dispense_submerge_speed":125,"dispense_submerge_mmFromBottom":2,"dispense_submerge_x_position":null,"dispense_submerge_y_position":null,"dispense_submerge_position_reference":"well-top","dispense_touchTip_checkbox":false,"dispense_touchTip_mmFromTop":null,"dispense_touchTip_speed":400,"dispense_touchTip_mmFromEdge":0,"dispense_wellOrder_first":"t2b","dispense_wellOrder_second":"l2r","dispense_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"dispense_x_position":0,"dispense_y_position":0,"disposalVolume_checkbox":true,"disposalVolume_volume":null,"dropTip_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","liquidClassesSupported":false,"liquidClass":"none","nozzles":null,"path":"single","pipette":"aacb3a59-52c4-4c4d-836f-44ed7c15327b","preWetTip":false,"pushOut_checkbox":false,"pushOut_volume":0,"tipRack":"opentrons/opentrons_96_filtertiprack_200ul/1","volume":"200","stepType":"moveLiquid","stepName":"Transfer 2 etOH","stepDetails":"","id":"96201c17-7966-4272-8934-991d738e5a2e","dispense_touchTip_mmfromTop":null},"20061511-5f17-4e25-8574-7f4ff32d6462":{"aspirate_airGap_checkbox":false,"aspirate_airGap_volume":null,"aspirate_delay_checkbox":false,"aspirate_delay_seconds":"1","aspirate_flowRate":100,"aspirate_labware":"60939c67-143a-4006-be03-4df87c0c8f51:opentrons/nest_12_reservoir_15ml/1","aspirate_mix_checkbox":false,"aspirate_mix_times":null,"aspirate_mix_volume":null,"aspirate_mmFromBottom":null,"aspirate_position_reference":"well-bottom","aspirate_retract_delay_seconds":0,"aspirate_retract_mmFromBottom":2,"aspirate_retract_speed":125,"aspirate_retract_x_position":null,"aspirate_retract_y_position":null,"aspirate_retract_position_reference":"well-top","aspirate_submerge_delay_seconds":0,"aspirate_submerge_speed":125,"aspirate_submerge_mmFromBottom":2,"aspirate_submerge_x_position":null,"aspirate_submerge_y_position":null,"aspirate_submerge_position_reference":"well-top","aspirate_touchTip_checkbox":false,"aspirate_touchTip_mmFromTop":null,"aspirate_touchTip_speed":400,"aspirate_touchTip_mmFromEdge":0,"aspirate_wellOrder_first":"t2b","aspirate_wellOrder_second":"l2r","aspirate_wells_grouped":false,"aspirate_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"aspirate_x_position":0,"aspirate_y_position":0,"blowout_checkbox":false,"blowout_flowRate":94,"blowout_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","changeTip":"always","conditioning_checkbox":false,"conditioning_volume":null,"dispense_airGap_checkbox":false,"dispense_airGap_volume":null,"dispense_delay_checkbox":false,"dispense_delay_seconds":"1","dispense_flowRate":250,"dispense_labware":"4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2","dispense_mix_checkbox":false,"dispense_mix_times":"5","dispense_mix_volume":"180","dispense_mmFromBottom":null,"dispense_position_reference":"well-bottom","dispense_retract_delay_seconds":0,"dispense_retract_mmFromBottom":2,"dispense_retract_speed":125,"dispense_retract_x_position":null,"dispense_retract_y_position":null,"dispense_retract_position_reference":"well-top","dispense_submerge_delay_seconds":0,"dispense_submerge_speed":125,"dispense_submerge_mmFromBottom":2,"dispense_submerge_x_position":null,"dispense_submerge_y_position":null,"dispense_submerge_position_reference":"well-top","dispense_touchTip_checkbox":false,"dispense_touchTip_mmFromTop":null,"dispense_touchTip_speed":400,"dispense_touchTip_mmFromEdge":0,"dispense_wellOrder_first":"t2b","dispense_wellOrder_second":"l2r","dispense_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"dispense_x_position":0,"dispense_y_position":0,"disposalVolume_checkbox":true,"disposalVolume_volume":null,"dropTip_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","liquidClassesSupported":false,"liquidClass":"none","nozzles":null,"path":"single","pipette":"aacb3a59-52c4-4c4d-836f-44ed7c15327b","preWetTip":false,"pushOut_checkbox":false,"pushOut_volume":0,"tipRack":"opentrons/opentrons_96_filtertiprack_200ul/1","volume":"200","stepType":"moveLiquid","stepName":"Transfer 2 etOH","stepDetails":"","id":"20061511-5f17-4e25-8574-7f4ff32d6462","dispense_touchTip_mmfromTop":null},"295202db-5d5b-4db7-bd2e-677c577a964e":{"aspirate_airGap_checkbox":false,"aspirate_airGap_volume":null,"aspirate_delay_checkbox":false,"aspirate_delay_seconds":"1","aspirate_flowRate":100,"aspirate_labware":"60939c67-143a-4006-be03-4df87c0c8f51:opentrons/nest_12_reservoir_15ml/1","aspirate_mix_checkbox":false,"aspirate_mix_times":null,"aspirate_mix_volume":null,"aspirate_mmFromBottom":null,"aspirate_position_reference":"well-bottom","aspirate_retract_delay_seconds":0,"aspirate_retract_mmFromBottom":2,"aspirate_retract_speed":125,"aspirate_retract_x_position":null,"aspirate_retract_y_position":null,"aspirate_retract_position_reference":"well-top","aspirate_submerge_delay_seconds":0,"aspirate_submerge_speed":125,"aspirate_submerge_mmFromBottom":2,"aspirate_submerge_x_position":null,"aspirate_submerge_y_position":null,"aspirate_submerge_position_reference":"well-top","aspirate_touchTip_checkbox":false,"aspirate_touchTip_mmFromTop":null,"aspirate_touchTip_speed":400,"aspirate_touchTip_mmFromEdge":0,"aspirate_wellOrder_first":"t2b","aspirate_wellOrder_second":"l2r","aspirate_wells_grouped":false,"aspirate_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"aspirate_x_position":0,"aspirate_y_position":0,"blowout_checkbox":false,"blowout_flowRate":94,"blowout_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","changeTip":"always","conditioning_checkbox":false,"conditioning_volume":null,"dispense_airGap_checkbox":false,"dispense_airGap_volume":null,"dispense_delay_checkbox":false,"dispense_delay_seconds":"1","dispense_flowRate":250,"dispense_labware":"4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2","dispense_mix_checkbox":false,"dispense_mix_times":"5","dispense_mix_volume":"180","dispense_mmFromBottom":null,"dispense_position_reference":"well-bottom","dispense_retract_delay_seconds":0,"dispense_retract_mmFromBottom":2,"dispense_retract_speed":125,"dispense_retract_x_position":null,"dispense_retract_y_position":null,"dispense_retract_position_reference":"well-top","dispense_submerge_delay_seconds":0,"dispense_submerge_speed":125,"dispense_submerge_mmFromBottom":2,"dispense_submerge_x_position":null,"dispense_submerge_y_position":null,"dispense_submerge_position_reference":"well-top","dispense_touchTip_checkbox":false,"dispense_touchTip_mmFromTop":null,"dispense_touchTip_speed":400,"dispense_touchTip_mmFromEdge":0,"dispense_wellOrder_first":"t2b","dispense_wellOrder_second":"l2r","dispense_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"dispense_x_position":0,"dispense_y_position":0,"disposalVolume_checkbox":true,"disposalVolume_volume":null,"dropTip_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","liquidClassesSupported":false,"liquidClass":"none","nozzles":null,"path":"single","pipette":"aacb3a59-52c4-4c4d-836f-44ed7c15327b","preWetTip":false,"pushOut_checkbox":false,"pushOut_volume":0,"tipRack":"opentrons/opentrons_96_filtertiprack_200ul/1","volume":"200","stepType":"moveLiquid","stepName":"Transfer 2 etOH","stepDetails":"","id":"295202db-5d5b-4db7-bd2e-677c577a964e","dispense_touchTip_mmfromTop":null},"25a900e8-c1c1-4358-bae7-e0ee485e7531":{"aspirate_airGap_checkbox":false,"aspirate_airGap_volume":null,"aspirate_delay_checkbox":false,"aspirate_delay_seconds":"1","aspirate_flowRate":100,"aspirate_labware":"60939c67-143a-4006-be03-4df87c0c8f51:opentrons/nest_12_reservoir_15ml/1","aspirate_mix_checkbox":false,"aspirate_mix_times":null,"aspirate_mix_volume":null,"aspirate_mmFromBottom":null,"aspirate_position_reference":"well-bottom","aspirate_retract_delay_seconds":0,"aspirate_retract_mmFromBottom":2,"aspirate_retract_speed":125,"aspirate_retract_x_position":null,"aspirate_retract_y_position":null,"aspirate_retract_position_reference":"well-top","aspirate_submerge_delay_seconds":0,"aspirate_submerge_speed":125,"aspirate_submerge_mmFromBottom":2,"aspirate_submerge_x_position":null,"aspirate_submerge_y_position":null,"aspirate_submerge_position_reference":"well-top","aspirate_touchTip_checkbox":false,"aspirate_touchTip_mmFromTop":null,"aspirate_touchTip_speed":400,"aspirate_touchTip_mmFromEdge":0,"aspirate_wellOrder_first":"t2b","aspirate_wellOrder_second":"l2r","aspirate_wells_grouped":false,"aspirate_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"aspirate_x_position":0,"aspirate_y_position":0,"blowout_checkbox":false,"blowout_flowRate":94,"blowout_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","changeTip":"always","conditioning_checkbox":false,"conditioning_volume":null,"dispense_airGap_checkbox":false,"dispense_airGap_volume":null,"dispense_delay_checkbox":false,"dispense_delay_seconds":"1","dispense_flowRate":250,"dispense_labware":"4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2","dispense_mix_checkbox":false,"dispense_mix_times":"20","dispense_mix_volume":"180","dispense_mmFromBottom":null,"dispense_position_reference":"well-bottom","dispense_retract_delay_seconds":0,"dispense_retract_mmFromBottom":2,"dispense_retract_speed":125,"dispense_retract_x_position":null,"dispense_retract_y_position":null,"dispense_retract_position_reference":"well-top","dispense_submerge_delay_seconds":0,"dispense_submerge_speed":125,"dispense_submerge_mmFromBottom":2,"dispense_submerge_x_position":null,"dispense_submerge_y_position":null,"dispense_submerge_position_reference":"well-top","dispense_touchTip_checkbox":false,"dispense_touchTip_mmFromTop":null,"dispense_touchTip_speed":400,"dispense_touchTip_mmFromEdge":0,"dispense_wellOrder_first":"t2b","dispense_wellOrder_second":"l2r","dispense_wells":["A1","A2","A3","A4","A5","A6","A7","A8","A9","A10","A11","A12"],"dispense_x_position":0,"dispense_y_position":0,"disposalVolume_checkbox":true,"disposalVolume_volume":null,"dropTip_location":"f790c4bb-5bd8-482b-a4ab-1941477eb450:trashBin","liquidClassesSupported":false,"liquidClass":"none","nozzles":null,"path":"single","pipette":"aacb3a59-52c4-4c4d-836f-44ed7c15327b","preWetTip":false,"pushOut_checkbox":false,"pushOut_volume":0,"tipRack":"opentrons/opentrons_96_filtertiprack_200ul/1","volume":"200","stepType":"moveLiquid","stepName":"Transfer 2 etOH","stepDetails":"","id":"25a900e8-c1c1-4358-bae7-e0ee485e7531","dispense_touchTip_mmfromTop":null},"07c676fc-a07f-4be7-a0fa-ea8e096f6de9":{"moduleId":null,"pauseAction":"untilResume","pauseMessage":"MIXXXXX","pauseTemperature":null,"pauseTime":null,"id":"07c676fc-a07f-4be7-a0fa-ea8e096f6de9","stepType":"pause","stepName":"pause","stepDetails":""},"74b94865-62a5-42f2-a2e2-732d584c0abf":{"moduleId":null,"pauseAction":"untilTime","pauseMessage":"","pauseTemperature":null,"pauseTime":"00:02:00","id":"74b94865-62a5-42f2-a2e2-732d584c0abf","stepType":"pause","stepName":"pause","stepDetails":""},"40f9d6ad-d31b-4cbb-93e8-a8d71a44e259":{"moduleId":null,"pauseAction":"untilTime","pauseMessage":"","pauseTemperature":null,"pauseTime":"00:02:00","id":"40f9d6ad-d31b-4cbb-93e8-a8d71a44e259","stepType":"pause","stepName":"pause","stepDetails":""},"5ceb05cd-1486-4608-99fb-763fd4076d8a":{"moduleId":null,"pauseAction":"untilResume","pauseMessage":"MIX AGAIN","pauseTemperature":null,"pauseTime":null,"id":"5ceb05cd-1486-4608-99fb-763fd4076d8a","stepType":"pause","stepName":"pause","stepDetails":""},"d653780e-90f0-406e-a25d-c0b0728658ce":{"id":"d653780e-90f0-406e-a25d-c0b0728658ce","stepType":"moveLabware","stepName":"move","stepDetails":"","stepNumber":0,"labware":"098d1e18-ac67-4d3f-9953-8193100f3032:opentrons/opentrons_96_filtertiprack_200ul/1","newLocation":"offDeck","useGripper":false},"c39188b9-1b64-4869-94fb-dec77f77e652":{"id":"c39188b9-1b64-4869-94fb-dec77f77e652","stepType":"moveLabware","stepName":"move","stepDetails":"","stepNumber":0,"labware":"5acf56ed-0866-4bfd-ac62-b3cf2ea43643:opentrons/opentrons_96_filtertiprack_200ul/1","newLocation":"offDeck","useGripper":false},"f99a04c7-b47d-4a96-9622-212a79e2da0c":{"id":"f99a04c7-b47d-4a96-9622-212a79e2da0c","stepType":"moveLabware","stepName":"move","stepDetails":"","stepNumber":0,"labware":"2083a99a-1bef-4058-9dab-bb8b1c5e7193:opentrons/opentrons_96_filtertiprack_200ul/1","newLocation":"offDeck","useGripper":false},"c49b6435-55fc-4457-bb34-6c84dd780bbf":{"id":"c49b6435-55fc-4457-bb34-6c84dd780bbf","stepType":"moveLabware","stepName":"move","stepDetails":"","stepNumber":0,"labware":"3207e71a-4d8b-41af-9722-7eecb0ab63ff:opentrons/opentrons_96_filtertiprack_200ul/1","newLocation":"offDeck","useGripper":false},"fe183f7b-f0f0-44b4-932a-9560d4dd91e2":{"id":"fe183f7b-f0f0-44b4-932a-9560d4dd91e2","stepType":"moveLabware","stepName":"move","stepDetails":"","stepNumber":0,"labware":"75993a1f-aaea-4f23-855c-0df3aaf0548d:opentrons/opentrons_96_filtertiprack_200ul/1","newLocation":"offDeck","useGripper":false},"6ae3d6b8-679c-47fd-9dbe-a7da7da1522f":{"id":"6ae3d6b8-679c-47fd-9dbe-a7da7da1522f","stepType":"moveLabware","stepName":"move","stepDetails":"","stepNumber":0,"labware":"e1775a47-5541-47be-b355-23060686f4ec:opentrons/opentrons_96_filtertiprack_200ul/1","newLocation":"offDeck","useGripper":false},"87bee2f4-bd4a-474e-85a7-faba399fd160":{"id":"87bee2f4-bd4a-474e-85a7-faba399fd160","stepType":"moveLabware","stepName":"move","stepDetails":"","stepNumber":0,"labware":"dbf6f265-080e-44cd-ac2e-badebbda965d:opentrons/opentrons_96_filtertiprack_200ul/1","newLocation":"4","useGripper":false},"82f5d8ec-51d7-47fb-a65a-f0b54658a312":{"id":"82f5d8ec-51d7-47fb-a65a-f0b54658a312","stepType":"moveLabware","stepName":"move","stepDetails":"","stepNumber":0,"labware":"a33d8ebc-15e6-4b26-8ac7-b43426260159:opentrons/opentrons_96_filtertiprack_200ul/1","newLocation":"5","useGripper":false},"dee28e52-c8b3-4afc-a3b6-2acd3763f689":{"id":"dee28e52-c8b3-4afc-a3b6-2acd3763f689","stepType":"moveLabware","stepName":"move","stepDetails":"","stepNumber":0,"labware":"f63139ca-de6c-4359-989d-9ae20f7b986e:opentrons/opentrons_96_filtertiprack_200ul/1","newLocation":"7","useGripper":false},"0745b6b5-499d-447e-8349-4ead523261de":{"id":"0745b6b5-499d-447e-8349-4ead523261de","stepType":"moveLabware","stepName":"move","stepDetails":"","stepNumber":0,"labware":"d6efb706-97d0-4036-97c0-0a217f0ef832:opentrons/opentrons_96_filtertiprack_200ul/1","newLocation":"8","useGripper":false},"b0086b25-4eb3-437b-bd9a-3ec5ae62ddfc":{"id":"b0086b25-4eb3-437b-bd9a-3ec5ae62ddfc","stepType":"moveLabware","stepName":"move","stepDetails":"","stepNumber":0,"labware":"f10f9790-e910-47a7-8a64-a64c400a14dd:opentrons/opentrons_96_filtertiprack_200ul/1","newLocation":"10","useGripper":false},"fb5f5616-97c4-4683-bbd1-a407016378e5":{"id":"fb5f5616-97c4-4683-bbd1-a407016378e5","stepType":"moveLabware","stepName":"move","stepDetails":"","stepNumber":0,"labware":"7bbf20bc-da2a-4c20-a46e-0c22d0585909:opentrons/opentrons_96_filtertiprack_200ul/1","newLocation":"11","useGripper":false},"4a8cee05-7b15-4f56-891b-a0f7e0bf732d":{"id":"4a8cee05-7b15-4f56-891b-a0f7e0bf732d","stepType":"moveLabware","stepName":"move","stepDetails":"","stepNumber":0,"labware":"dbf6f265-080e-44cd-ac2e-badebbda965d:opentrons/opentrons_96_filtertiprack_200ul/1","newLocation":"offDeck","useGripper":false},"68b31e05-e14a-4172-a993-21d7e5bd8c99":{"id":"68b31e05-e14a-4172-a993-21d7e5bd8c99","stepType":"moveLabware","stepName":"move","stepDetails":"","stepNumber":0,"labware":"33c5bee3-7687-46ad-bc91-8eacf2730958:opentrons/opentrons_96_filtertiprack_200ul/1","newLocation":"4","useGripper":false}},"orderedStepIds":["496e8f80-c6ad-4e7a-aa20-f22183f2e804","dfdbd43e-82c8-4e39-819a-c188b8ebce98","25840860-df5f-4266-b72b-8e41eeebe86e","2df0aca7-656f-4df9-989e-a5fd29538d81","f77427f6-5708-42d1-b0d6-68a9734e1e93","50abc39a-4266-42d1-aecc-24c8b59e3ff5","363fefbb-7bbc-4cfb-b332-02665cbbf311","ca31245f-4839-4052-a404-b56b824a5725","d39e827d-a3ca-4efa-8b7a-2c68af12012c","84fff37f-e8e8-4aed-a4bb-fa83fd484a5d","74b94865-62a5-42f2-a2e2-732d584c0abf","d653780e-90f0-406e-a25d-c0b0728658ce","c39188b9-1b64-4869-94fb-dec77f77e652","f99a04c7-b47d-4a96-9622-212a79e2da0c","c49b6435-55fc-4457-bb34-6c84dd780bbf","fe183f7b-f0f0-44b4-932a-9560d4dd91e2","6ae3d6b8-679c-47fd-9dbe-a7da7da1522f","87bee2f4-bd4a-474e-85a7-faba399fd160","82f5d8ec-51d7-47fb-a65a-f0b54658a312","dee28e52-c8b3-4afc-a3b6-2acd3763f689","0745b6b5-499d-447e-8349-4ead523261de","b0086b25-4eb3-437b-bd9a-3ec5ae62ddfc","fb5f5616-97c4-4683-bbd1-a407016378e5","1c07525b-6889-4085-b1e6-976ff8847504","54284f24-859c-4fb3-aa87-50abddf34745","1273a668-952e-40fb-9c5a-e2f4d428fbdb","920cb844-413a-42d7-a14b-cfdaa948e76e","2531f974-4ad1-4fbf-8fca-6ea22c700c97","391723e8-5508-4ce1-912e-9141a49547da","988c7aee-ffd1-4030-bc77-2d621645217b","96201c17-7966-4272-8934-991d738e5a2e","295202db-5d5b-4db7-bd2e-677c577a964e","20061511-5f17-4e25-8574-7f4ff32d6462","4a8cee05-7b15-4f56-891b-a0f7e0bf732d","68b31e05-e14a-4172-a993-21d7e5bd8c99","25a900e8-c1c1-4358-bae7-e0ee485e7531","07c676fc-a07f-4be7-a0fa-ea8e096f6de9","40f9d6ad-d31b-4cbb-93e8-a8d71a44e259","5ceb05cd-1486-4608-99fb-763fd4076d8a"],"pipettes":{"aacb3a59-52c4-4c4d-836f-44ed7c15327b":{"pipetteName":"p300_multi_gen2"}},"modules":{"67ebfe28-74de-44b0-a3ba-df207257764b:magneticModuleType":{"model":"magneticModuleV2"}},"labware":{"0fac8ce0-5c68-448d-a009-4581e6b2bf3a:opentrons/nest_1_reservoir_195ml/2":{"displayName":"NEST 1 Well Reservoir 195 mL","labwareDefURI":"opentrons/nest_1_reservoir_195ml/2"},"05b83750-09a3-41c4-b1bd-849671123c05:opentrons/nest_12_reservoir_15ml/1":{"displayName":"NEST 12 Well Reservoir 15 mL","labwareDefURI":"opentrons/nest_12_reservoir_15ml/1"},"60939c67-143a-4006-be03-4df87c0c8f51:opentrons/nest_12_reservoir_15ml/1":{"displayName":"NEST 12 Well Reservoir 15 mL","labwareDefURI":"opentrons/nest_12_reservoir_15ml/1"},"4b4a6520-1a98-4e74-ad1e-e70889be461b:opentrons/nest_96_wellplate_2ml_deep/2":{"displayName":"NEST 96 Deep Well Plate 2mL","labwareDefURI":"opentrons/nest_96_wellplate_2ml_deep/2"},"098d1e18-ac67-4d3f-9953-8193100f3032:opentrons/opentrons_96_filtertiprack_200ul/1":{"displayName":"Opentrons OT-2 96 Filter Tip Rack 200 µL","labwareDefURI":"opentrons/opentrons_96_filtertiprack_200ul/1"},"5acf56ed-0866-4bfd-ac62-b3cf2ea43643:opentrons/opentrons_96_filtertiprack_200ul/1":{"displayName":"Opentrons OT-2 96 Filter Tip Rack 200 µL (1)","labwareDefURI":"opentrons/opentrons_96_filtertiprack_200ul/1"},"2083a99a-1bef-4058-9dab-bb8b1c5e7193:opentrons/opentrons_96_filtertiprack_200ul/1":{"displayName":"Opentrons OT-2 96 Filter Tip Rack 200 µL (2)","labwareDefURI":"opentrons/opentrons_96_filtertiprack_200ul/1"},"3207e71a-4d8b-41af-9722-7eecb0ab63ff:opentrons/opentrons_96_filtertiprack_200ul/1":{"displayName":"Opentrons OT-2 96 Filter Tip Rack 200 µL (3)","labwareDefURI":"opentrons/opentrons_96_filtertiprack_200ul/1"},"75993a1f-aaea-4f23-855c-0df3aaf0548d:opentrons/opentrons_96_filtertiprack_200ul/1":{"displayName":"Opentrons OT-2 96 Filter Tip Rack 200 µL (4)","labwareDefURI":"opentrons/opentrons_96_filtertiprack_200ul/1"},"e1775a47-5541-47be-b355-23060686f4ec:opentrons/opentrons_96_filtertiprack_200ul/1":{"displayName":"Opentrons OT-2 96 Filter Tip Rack 200 µL (5)","labwareDefURI":"opentrons/opentrons_96_filtertiprack_200ul/1"},"dbf6f265-080e-44cd-ac2e-badebbda965d:opentrons/opentrons_96_filtertiprack_200ul/1":{"displayName":"Opentrons OT-2 96 Filter Tip Rack 200 µL (6)","labwareDefURI":"opentrons/opentrons_96_filtertiprack_200ul/1"},"a33d8ebc-15e6-4b26-8ac7-b43426260159:opentrons/opentrons_96_filtertiprack_200ul/1":{"displayName":"Opentrons OT-2 96 Filter Tip Rack 200 µL (7)","labwareDefURI":"opentrons/opentrons_96_filtertiprack_200ul/1"},"f63139ca-de6c-4359-989d-9ae20f7b986e:opentrons/opentrons_96_filtertiprack_200ul/1":{"displayName":"Opentrons OT-2 96 Filter Tip Rack 200 µL (8)","labwareDefURI":"opentrons/opentrons_96_filtertiprack_200ul/1"},"d6efb706-97d0-4036-97c0-0a217f0ef832:opentrons/opentrons_96_filtertiprack_200ul/1":{"displayName":"Opentrons OT-2 96 Filter Tip Rack 200 µL (9)","labwareDefURI":"opentrons/opentrons_96_filtertiprack_200ul/1"},"f10f9790-e910-47a7-8a64-a64c400a14dd:opentrons/opentrons_96_filtertiprack_200ul/1":{"displayName":"Opentrons OT-2 96 Filter Tip Rack 200 µL (10)","labwareDefURI":"opentrons/opentrons_96_filtertiprack_200ul/1"},"7bbf20bc-da2a-4c20-a46e-0c22d0585909:opentrons/opentrons_96_filtertiprack_200ul/1":{"displayName":"Opentrons OT-2 96 Filter Tip Rack 200 µL (11)","labwareDefURI":"opentrons/opentrons_96_filtertiprack_200ul/1"},"33c5bee3-7687-46ad-bc91-8eacf2730958:opentrons/opentrons_96_filtertiprack_200ul/1":{"displayName":"Opentrons OT-2 96 Filter Tip Rack 200 µL (12)","labwareDefURI":"opentrons/opentrons_96_filtertiprack_200ul/1"}}}},"metadata":{"protocolName":"2ndprotocol","author":"MCS_EnGeL","description":"This protocol contains the 1st and 2nd wash of 80% EtOH. ","created":1748987725389,"lastModified":1758296140217,"category":null,"subcategory":null,"tags":[],"source":"Protocol Designer"}}"""
