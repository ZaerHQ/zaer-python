from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.step_action import StepAction
from ..models.step_flag import StepFlag
from ..models.step_outcome import StepOutcome
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.answered import Answered
  from ..models.look import Look
  from ..models.map_ref import MapRef
  from ..models.page_ref import PageRef
  from ..models.picture import Picture
  from ..models.step_feelings_type_0 import StepFeelingsType0
  from ..models.step_pointer_type_0 import StepPointerType0
  from ..models.step_target_moved_type_0 import StepTargetMovedType0
  from ..models.thought import Thought
  from ..models.typed import Typed





T = TypeVar("T", bound="Step")



@_attrs_define
class Step:
    """ 
        Attributes:
            step (int): 1 first.
            of (int):
            action (None | StepAction):
            outcome (StepOutcome):
            flags (list[StepFlag]):
            page (None | PageRef):
            thought (None | Thought): (site)
            time_ms (float | None):
            pause_ms (float | None):
            answer (Answered | None):
            looks (list[Look]):
            feelings (None | StepFeelingsType0):
            screen (None | Picture):
            pointer (None | StepPointerType0 | Unset):
            typing (list[Typed] | Unset):
            frames (list[Picture] | Unset):
            target_moved (None | StepTargetMovedType0 | Unset):
            maps (list[MapRef] | Unset):
     """

    step: int
    of: int
    action: None | StepAction
    outcome: StepOutcome
    flags: list[StepFlag]
    page: None | PageRef
    thought: None | Thought
    time_ms: float | None
    pause_ms: float | None
    answer: Answered | None
    looks: list[Look]
    feelings: None | StepFeelingsType0
    screen: None | Picture
    pointer: None | StepPointerType0 | Unset = UNSET
    typing: list[Typed] | Unset = UNSET
    frames: list[Picture] | Unset = UNSET
    target_moved: None | StepTargetMovedType0 | Unset = UNSET
    maps: list[MapRef] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.answered import Answered # noqa: PLC0415
        from ..models.look import Look # noqa: PLC0415
        from ..models.map_ref import MapRef # noqa: PLC0415
        from ..models.page_ref import PageRef # noqa: PLC0415
        from ..models.picture import Picture # noqa: PLC0415
        from ..models.step_feelings_type_0 import StepFeelingsType0 # noqa: PLC0415
        from ..models.step_pointer_type_0 import StepPointerType0 # noqa: PLC0415
        from ..models.step_target_moved_type_0 import StepTargetMovedType0 # noqa: PLC0415
        from ..models.thought import Thought # noqa: PLC0415
        from ..models.typed import Typed # noqa: PLC0415
        step = self.step

        of = self.of

        action: None | str
        if isinstance(self.action, StepAction):
            action = self.action.value
        else:
            action = self.action

        outcome = self.outcome.value

        flags = []
        for flags_item_data in self.flags:
            flags_item = flags_item_data.value
            flags.append(flags_item)



        page: dict[str, Any] | None
        if isinstance(self.page, PageRef):
            page = self.page.to_dict()
        else:
            page = self.page

        thought: dict[str, Any] | None
        if isinstance(self.thought, Thought):
            thought = self.thought.to_dict()
        else:
            thought = self.thought

        time_ms: float | None
        time_ms = self.time_ms

        pause_ms: float | None
        pause_ms = self.pause_ms

        answer: dict[str, Any] | None
        if isinstance(self.answer, Answered):
            answer = self.answer.to_dict()
        else:
            answer = self.answer

        looks = []
        for looks_item_data in self.looks:
            looks_item = looks_item_data.to_dict()
            looks.append(looks_item)



        feelings: dict[str, Any] | None
        if isinstance(self.feelings, StepFeelingsType0):
            feelings = self.feelings.to_dict()
        else:
            feelings = self.feelings

        screen: dict[str, Any] | None
        if isinstance(self.screen, Picture):
            screen = self.screen.to_dict()
        else:
            screen = self.screen

        pointer: dict[str, Any] | None | Unset
        if isinstance(self.pointer, Unset):
            pointer = UNSET
        elif isinstance(self.pointer, StepPointerType0):
            pointer = self.pointer.to_dict()
        else:
            pointer = self.pointer

        typing: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.typing, Unset):
            typing = []
            for typing_item_data in self.typing:
                typing_item = typing_item_data.to_dict()
                typing.append(typing_item)



        frames: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.frames, Unset):
            frames = []
            for frames_item_data in self.frames:
                frames_item = frames_item_data.to_dict()
                frames.append(frames_item)



        target_moved: dict[str, Any] | None | Unset
        if isinstance(self.target_moved, Unset):
            target_moved = UNSET
        elif isinstance(self.target_moved, StepTargetMovedType0):
            target_moved = self.target_moved.to_dict()
        else:
            target_moved = self.target_moved

        maps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.maps, Unset):
            maps = []
            for maps_item_data in self.maps:
                maps_item = maps_item_data.to_dict()
                maps.append(maps_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "step": step,
            "of": of,
            "action": action,
            "outcome": outcome,
            "flags": flags,
            "page": page,
            "thought": thought,
            "time_ms": time_ms,
            "pause_ms": pause_ms,
            "answer": answer,
            "looks": looks,
            "feelings": feelings,
            "screen": screen,
        })
        if pointer is not UNSET:
            field_dict["pointer"] = pointer
        if typing is not UNSET:
            field_dict["typing"] = typing
        if frames is not UNSET:
            field_dict["frames"] = frames
        if target_moved is not UNSET:
            field_dict["target_moved"] = target_moved
        if maps is not UNSET:
            field_dict["maps"] = maps

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.answered import Answered # noqa: PLC0415
        from ..models.look import Look # noqa: PLC0415
        from ..models.map_ref import MapRef # noqa: PLC0415
        from ..models.page_ref import PageRef # noqa: PLC0415
        from ..models.picture import Picture # noqa: PLC0415
        from ..models.step_feelings_type_0 import StepFeelingsType0 # noqa: PLC0415
        from ..models.step_pointer_type_0 import StepPointerType0 # noqa: PLC0415
        from ..models.step_target_moved_type_0 import StepTargetMovedType0 # noqa: PLC0415
        from ..models.thought import Thought # noqa: PLC0415
        from ..models.typed import Typed # noqa: PLC0415
        d = dict(src_dict)
        step = d.pop("step")

        of = d.pop("of")

        def _parse_action(data: object) -> None | StepAction:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                action_type_0 = StepAction(data)



                return action_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StepAction, data)

        action = _parse_action(d.pop("action"))


        outcome = StepOutcome(d.pop("outcome"))




        flags = []
        _flags = d.pop("flags")
        for flags_item_data in (_flags):
            flags_item = StepFlag(flags_item_data)



            flags.append(flags_item)


        def _parse_page(data: object) -> None | PageRef:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                page_type_0 = PageRef.from_dict(data)



                return page_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PageRef, data)

        page = _parse_page(d.pop("page"))


        def _parse_thought(data: object) -> None | Thought:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                thought_type_0 = Thought.from_dict(data)



                return thought_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Thought, data)

        thought = _parse_thought(d.pop("thought"))


        def _parse_time_ms(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        time_ms = _parse_time_ms(d.pop("time_ms"))


        def _parse_pause_ms(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        pause_ms = _parse_pause_ms(d.pop("pause_ms"))


        def _parse_answer(data: object) -> Answered | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                answer_type_0 = Answered.from_dict(data)



                return answer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Answered | None, data)

        answer = _parse_answer(d.pop("answer"))


        looks = []
        _looks = d.pop("looks")
        for looks_item_data in (_looks):
            looks_item = Look.from_dict(looks_item_data)



            looks.append(looks_item)


        def _parse_feelings(data: object) -> None | StepFeelingsType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                feelings_type_0 = StepFeelingsType0.from_dict(data)



                return feelings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StepFeelingsType0, data)

        feelings = _parse_feelings(d.pop("feelings"))


        def _parse_screen(data: object) -> None | Picture:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                screen_type_0 = Picture.from_dict(data)



                return screen_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Picture, data)

        screen = _parse_screen(d.pop("screen"))


        def _parse_pointer(data: object) -> None | StepPointerType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pointer_type_0 = StepPointerType0.from_dict(data)



                return pointer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StepPointerType0 | Unset, data)

        pointer = _parse_pointer(d.pop("pointer", UNSET))


        _typing = d.pop("typing", UNSET)
        typing: list[Typed] | Unset = UNSET
        if _typing is not UNSET:
            typing = []
            for typing_item_data in _typing:
                typing_item = Typed.from_dict(typing_item_data)



                typing.append(typing_item)


        _frames = d.pop("frames", UNSET)
        frames: list[Picture] | Unset = UNSET
        if _frames is not UNSET:
            frames = []
            for frames_item_data in _frames:
                frames_item = Picture.from_dict(frames_item_data)



                frames.append(frames_item)


        def _parse_target_moved(data: object) -> None | StepTargetMovedType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                target_moved_type_0 = StepTargetMovedType0.from_dict(data)



                return target_moved_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StepTargetMovedType0 | Unset, data)

        target_moved = _parse_target_moved(d.pop("target_moved", UNSET))


        _maps = d.pop("maps", UNSET)
        maps: list[MapRef] | Unset = UNSET
        if _maps is not UNSET:
            maps = []
            for maps_item_data in _maps:
                maps_item = MapRef.from_dict(maps_item_data)



                maps.append(maps_item)


        step = cls(
            step=step,
            of=of,
            action=action,
            outcome=outcome,
            flags=flags,
            page=page,
            thought=thought,
            time_ms=time_ms,
            pause_ms=pause_ms,
            answer=answer,
            looks=looks,
            feelings=feelings,
            screen=screen,
            pointer=pointer,
            typing=typing,
            frames=frames,
            target_moved=target_moved,
            maps=maps,
        )


        step.additional_properties = d
        return step

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
