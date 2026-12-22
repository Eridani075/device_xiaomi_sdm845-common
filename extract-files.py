#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: 2025 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/xiaomi/sdm845-common',
    'hardware/qcom-caf/sm8250',
    'hardware/qcom-caf/wlan',
    'hardware/xiaomi',
    'vendor/qcom/opensource/commonsys-intf/display',
    'vendor/qcom/opensource/commonsys/display',
    'vendor/qcom/opensource/dataservices',
    'vendor/qcom/opensource/display',
]


def lib_fixup_vendor_suffix(lib: str, partition: str, *args, **kwargs):
    return f'{lib}_{partition}' if partition == 'vendor' else None


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    (
        'com.qualcomm.qti.dpm.api@1.0',
        'libmmosal',
        'vendor.qti.hardware.fm@1.0',
        'vendor.qti.hardware.wifidisplaysession@1.0',
        'vendor.qti.imsrtpservice@3.0',
    ): lib_fixup_vendor_suffix,
}

blob_fixups: blob_fixups_user_type = {
    'system/framework/WfdCommon.jar': blob_fixup()
        .apktool_patch('blob-patches/WfdCommon.patch'),
    'system_ext/lib64/libwfdservice.so': blob_fixup()
        .replace_needed('android.media.audio.common.types-V4-cpp.so', 'android.media.audio.common.types-V5-cpp.so'),
    'vendor/bin/pm-service': blob_fixup()
        .add_needed('libutils-v33.so'),
    'vendor/etc/seccomp_policy/atfwd@2.0.policy': blob_fixup()
        .add_line_if_missing('gettid: 1'),
    'vendor/lib/hw/vulkan.adreno.so': blob_fixup()
        .sig_replace(
            'b0 00 b0 00 a6 00 a6 00 a6 00 a6 00 a6 00 a6 00 a6 00 b0 00 b0 00 b0 00',
            'b0 00 b0 00 a6 00 a6 00 aa 00 a6 00 a6 00 a6 00 a6 00 b0 00 b0 00 b0 00',
        )
        .sig_replace(
            '4a f2 20 40 1d 90 0a e0 45 f2 51 41 c3 f2 46 11 88 42 f5 d0 1d a9',
            '4a f2 20 40 1d 90 0a e0 b0 f5 1a 7f 02 d1 4a f6 10 00 04 e0 1d a9',
        ),
    'vendor/lib/libadreno_utils.so': blob_fixup()
        .sig_replace(
            'fb f7 7a ba 41 f2 78 50 70 47',
            '80 20 70 47 41 f2 78 50 70 47',
        ),
    'vendor/lib/libqcodec2.so': blob_fixup()
        .sig_replace(
            '40 f6 04 40 45 f8 04 1f c7 f6 a3 70',
            '45 f2 59 60 45 f8 04 1f c3 f2 31 20',
        )
        .sig_replace(
            '40 f6 04 41 c7 f6 a3 71 8d 42 08 d1 08 21 c1 60 04 21 50 68 01 61 03 21',
            '45 f2 59 61 c3 f2 31 21 8d 42 08 d1 08 21 c1 60 04 21 50 68 01 61 01 21',
        ),
    'vendor/lib64/hw/vulkan.adreno.so': blob_fixup()
        .sig_replace(
            '3f 96 02 71 48 01 00 54 09 f8 ff b0 29 c1 08 91 8a 00 00 10 2b 69 71 38 4a 09 0b 8b 40 01 1f d6 09 84 94 52 a9 83 1d b8 0c 00 00 14 e9 03 1a 2a 3a 8a 8a 52 da 28 a6 72 9f 03 1a 6b fa 03 09 2a 00 ff ff 54',
            '3f 96 02 71 88 01 00 54 09 f8 ff b0 29 c1 08 91 8a 00 00 10 2b 69 71 38 4a 09 0b 8b 40 01 1f d6 09 84 94 52 0a 02 95 52 9f a3 09 71 49 01 89 1a 0a 00 00 14 2a 8a 8a 52 ca 28 a6 72 9f 03 0a 6b 00 ff ff 54',
        ),
    'vendor/lib64/libadreno_utils.so': blob_fixup()
        .sig_replace(
            '76 ed ff 17 00 00 00 00 00 af 82 52 c0 03 5f d6',
            '00 10 80 52 c0 03 5f d6 00 af 82 52 c0 03 5f d6',
        ),
    ('vendor/lib/hw/audio.primary.sdm845.so', 'vendor/lib/hw/sound_trigger.primary.sdm845.so', 'vendor/lib/libaudioroute_ext.so'): blob_fixup()
        .replace_needed('libaudioroute.so', 'libaudioroute-v34.so'),
    ('vendor/lib64/libwvhidl.so', 'vendor/lib64/mediadrm/libwvdrmengine.so'): blob_fixup()
        .add_needed('libcrypto_shim.so'),
    ('vendor/lib/hw/audio.primary.sdm845.so', 'vendor/lib/hw/sound_trigger.primary.sdm845.so', 'vendor/lib/libaudioroute_ext.so'): blob_fixup()
        .replace_needed('libaudioroute.so', 'libaudioroute-v34.so'),
}  # fmt: skip

module = ExtractUtilsModule(
    'sdm845-common',
    'xiaomi',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
