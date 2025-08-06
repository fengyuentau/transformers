# coding=utf-8
# Copyright 2025 the HuggingFace Team. All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from ..llava.configuration_llava import LlavaConfig
from ..llava.modeling_llava import (
    LlavaCausalLMOutputWithPast,
    LlavaForConditionalGeneration,
    LlavaModel,
    LlavaModelOutputWithPast,
    LlavaMultiModalProjector,
    LlavaPreTrainedModel,
)


class FastVlmConfig(LlavaConfig):
    pass


class FastVlmModelOutputWithPast(LlavaModelOutputWithPast):
    pass


class FastVlmCausalLMOutputWithPast(LlavaCausalLMOutputWithPast):
    pass


class FastVlmMultiModalProjector(LlavaMultiModalProjector):
    pass


class FastVlmPreTrainedModel(LlavaPreTrainedModel):
    pass


class FastVlmModel(LlavaModel):
    pass


class FastVlmForConditionalGeneration(LlavaForConditionalGeneration):
    pass


__all__ = [
    "FastVlmConfig",
    "FastVlmForConditionalGeneration",
    "FastVlmPreTrainedModel",
    "FastVlmModel",
]
