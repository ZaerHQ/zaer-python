from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.content import Content
  from ..models.history import History
  from ..models.issue import Issue
  from ..models.page import Page
  from ..models.run import Run
  from ..models.technical import Technical
  from ..models.visitor import Visitor
  from ..models.win import Win





T = TypeVar("T", bound="Report")



@_attrs_define
class Report:
    """ 
        Attributes:
            run (Run): A run: a draft, going, or ended. `note`: a fixed line on how far to trust it; show it unchanged.
            issues (list[Issue]):
            visitors (list[Visitor]):
            pages (list[Page]):
            wins (list[Win]):
            technical (None | Technical):
            content (Content | None):
            history (History):
     """

    run: Run
    issues: list[Issue]
    visitors: list[Visitor]
    pages: list[Page]
    wins: list[Win]
    technical: None | Technical
    content: Content | None
    history: History
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content import Content # noqa: PLC0415
        from ..models.history import History # noqa: PLC0415
        from ..models.issue import Issue # noqa: PLC0415
        from ..models.page import Page # noqa: PLC0415
        from ..models.run import Run # noqa: PLC0415
        from ..models.technical import Technical # noqa: PLC0415
        from ..models.visitor import Visitor # noqa: PLC0415
        from ..models.win import Win # noqa: PLC0415
        run = self.run.to_dict()

        issues = []
        for issues_item_data in self.issues:
            issues_item = issues_item_data.to_dict()
            issues.append(issues_item)



        visitors = []
        for visitors_item_data in self.visitors:
            visitors_item = visitors_item_data.to_dict()
            visitors.append(visitors_item)



        pages = []
        for pages_item_data in self.pages:
            pages_item = pages_item_data.to_dict()
            pages.append(pages_item)



        wins = []
        for wins_item_data in self.wins:
            wins_item = wins_item_data.to_dict()
            wins.append(wins_item)



        technical: dict[str, Any] | None
        if isinstance(self.technical, Technical):
            technical = self.technical.to_dict()
        else:
            technical = self.technical

        content: dict[str, Any] | None
        if isinstance(self.content, Content):
            content = self.content.to_dict()
        else:
            content = self.content

        history = self.history.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "run": run,
            "issues": issues,
            "visitors": visitors,
            "pages": pages,
            "wins": wins,
            "technical": technical,
            "content": content,
            "history": history,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content import Content # noqa: PLC0415
        from ..models.history import History # noqa: PLC0415
        from ..models.issue import Issue # noqa: PLC0415
        from ..models.page import Page # noqa: PLC0415
        from ..models.run import Run # noqa: PLC0415
        from ..models.technical import Technical # noqa: PLC0415
        from ..models.visitor import Visitor # noqa: PLC0415
        from ..models.win import Win # noqa: PLC0415
        d = dict(src_dict)
        run = Run.from_dict(d.pop("run"))




        issues = []
        _issues = d.pop("issues")
        for issues_item_data in (_issues):
            issues_item = Issue.from_dict(issues_item_data)



            issues.append(issues_item)


        visitors = []
        _visitors = d.pop("visitors")
        for visitors_item_data in (_visitors):
            visitors_item = Visitor.from_dict(visitors_item_data)



            visitors.append(visitors_item)


        pages = []
        _pages = d.pop("pages")
        for pages_item_data in (_pages):
            pages_item = Page.from_dict(pages_item_data)



            pages.append(pages_item)


        wins = []
        _wins = d.pop("wins")
        for wins_item_data in (_wins):
            wins_item = Win.from_dict(wins_item_data)



            wins.append(wins_item)


        def _parse_technical(data: object) -> None | Technical:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                technical_type_0 = Technical.from_dict(data)



                return technical_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Technical, data)

        technical = _parse_technical(d.pop("technical"))


        def _parse_content(data: object) -> Content | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                content_type_0 = Content.from_dict(data)



                return content_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Content | None, data)

        content = _parse_content(d.pop("content"))


        history = History.from_dict(d.pop("history"))




        report = cls(
            run=run,
            issues=issues,
            visitors=visitors,
            pages=pages,
            wins=wins,
            technical=technical,
            content=content,
            history=history,
        )


        report.additional_properties = d
        return report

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
