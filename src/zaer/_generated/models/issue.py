from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.heuristic import Heuristic
from ..models.issue_group import IssueGroup
from ..models.issue_status import IssueStatus
from ..models.severity import Severity
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.change import Change
  from ..models.cited_rule import CitedRule
  from ..models.fix import Fix
  from ..models.fix_preview import FixPreview
  from ..models.issue_cost import IssueCost
  from ..models.issue_quote import IssueQuote
  from ..models.issue_struggled_how import IssueStruggledHow
  from ..models.issue_visitor import IssueVisitor
  from ..models.moment import Moment
  from ..models.page_ref import PageRef
  from ..models.struggled import Struggled
  from ..models.was_this_right import WasThisRight
  from ..models.why_it_matters import WhyItMatters





T = TypeVar("T", bound="Issue")



@_attrs_define
class Issue:
    """ An issue the visitors met, or one the expert review found. `note`: "Our AI review can miss some issues."

        Attributes:
            id (str): `iss_...`
            group (IssueGroup):
            severity (Severity):
            title (str): (site)
            what_happened (str):
            what_to_do (str):
            status (IssueStatus):
            status_settable (bool):
            comment (None | str):
            check_again (bool):
            pages (list[PageRef]):
            site_wide (bool):
            struggled (None | Struggled):
            moment (Moment | None):
            fix (Fix | None):
            fix_withheld (bool): A fix was written but failed the check before it leaves.
            change (Change | None):
            rule (CitedRule | None):
            heuristic (Heuristic | None):
            outside_rules (bool):
            quotes (list[IssueQuote]):
            struggled_how (IssueStruggledHow):
            joined (list[str]):
            note (str):
            suggested_copy (None | str | Unset):
            why_it_matters (list[WhyItMatters] | Unset):
            element (None | str | Unset): (site)
            cost (IssueCost | None | Unset):
            visitors (list[IssueVisitor] | Unset):
            check (FixPreview | None | Unset):
            was_this_right (None | Unset | WasThisRight):
            experimental (bool | Unset): A newer check still being tuned found it alone: treat it as a hint. Never in the
                score, the counts or the top issues; `note` says so. Default: False.
            quick_check (bool | Unset): It comes from the Quick check, Zaer's own walk before the visitors, on a page no
                visitor reached. Never in the counts or the top issues. Default: False.
     """

    id: str
    group: IssueGroup
    severity: Severity
    title: str
    what_happened: str
    what_to_do: str
    status: IssueStatus
    status_settable: bool
    comment: None | str
    check_again: bool
    pages: list[PageRef]
    site_wide: bool
    struggled: None | Struggled
    moment: Moment | None
    fix: Fix | None
    fix_withheld: bool
    change: Change | None
    rule: CitedRule | None
    heuristic: Heuristic | None
    outside_rules: bool
    quotes: list[IssueQuote]
    struggled_how: IssueStruggledHow
    joined: list[str]
    note: str
    suggested_copy: None | str | Unset = UNSET
    why_it_matters: list[WhyItMatters] | Unset = UNSET
    element: None | str | Unset = UNSET
    cost: IssueCost | None | Unset = UNSET
    visitors: list[IssueVisitor] | Unset = UNSET
    check: FixPreview | None | Unset = UNSET
    was_this_right: None | Unset | WasThisRight = UNSET
    experimental: bool | Unset = False
    quick_check: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.change import Change # noqa: PLC0415
        from ..models.cited_rule import CitedRule # noqa: PLC0415
        from ..models.fix import Fix # noqa: PLC0415
        from ..models.fix_preview import FixPreview # noqa: PLC0415
        from ..models.issue_cost import IssueCost # noqa: PLC0415
        from ..models.issue_quote import IssueQuote # noqa: PLC0415
        from ..models.issue_struggled_how import IssueStruggledHow # noqa: PLC0415
        from ..models.issue_visitor import IssueVisitor # noqa: PLC0415
        from ..models.moment import Moment # noqa: PLC0415
        from ..models.page_ref import PageRef # noqa: PLC0415
        from ..models.struggled import Struggled # noqa: PLC0415
        from ..models.was_this_right import WasThisRight # noqa: PLC0415
        from ..models.why_it_matters import WhyItMatters # noqa: PLC0415
        id = self.id

        group = self.group.value

        severity = self.severity.value

        title = self.title

        what_happened = self.what_happened

        what_to_do = self.what_to_do

        status = self.status.value

        status_settable = self.status_settable

        comment: None | str
        comment = self.comment

        check_again = self.check_again

        pages = []
        for pages_item_data in self.pages:
            pages_item = pages_item_data.to_dict()
            pages.append(pages_item)



        site_wide = self.site_wide

        struggled: dict[str, Any] | None
        if isinstance(self.struggled, Struggled):
            struggled = self.struggled.to_dict()
        else:
            struggled = self.struggled

        moment: dict[str, Any] | None
        if isinstance(self.moment, Moment):
            moment = self.moment.to_dict()
        else:
            moment = self.moment

        fix: dict[str, Any] | None
        if isinstance(self.fix, Fix):
            fix = self.fix.to_dict()
        else:
            fix = self.fix

        fix_withheld = self.fix_withheld

        change: dict[str, Any] | None
        if isinstance(self.change, Change):
            change = self.change.to_dict()
        else:
            change = self.change

        rule: dict[str, Any] | None
        if isinstance(self.rule, CitedRule):
            rule = self.rule.to_dict()
        else:
            rule = self.rule

        heuristic: None | str
        if isinstance(self.heuristic, Heuristic):
            heuristic = self.heuristic.value
        else:
            heuristic = self.heuristic

        outside_rules = self.outside_rules

        quotes = []
        for quotes_item_data in self.quotes:
            quotes_item = quotes_item_data.to_dict()
            quotes.append(quotes_item)



        struggled_how = self.struggled_how.to_dict()

        joined = self.joined



        note = self.note

        suggested_copy: None | str | Unset
        if isinstance(self.suggested_copy, Unset):
            suggested_copy = UNSET
        else:
            suggested_copy = self.suggested_copy

        why_it_matters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.why_it_matters, Unset):
            why_it_matters = []
            for why_it_matters_item_data in self.why_it_matters:
                why_it_matters_item = why_it_matters_item_data.to_dict()
                why_it_matters.append(why_it_matters_item)



        element: None | str | Unset
        if isinstance(self.element, Unset):
            element = UNSET
        else:
            element = self.element

        cost: dict[str, Any] | None | Unset
        if isinstance(self.cost, Unset):
            cost = UNSET
        elif isinstance(self.cost, IssueCost):
            cost = self.cost.to_dict()
        else:
            cost = self.cost

        visitors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.visitors, Unset):
            visitors = []
            for visitors_item_data in self.visitors:
                visitors_item = visitors_item_data.to_dict()
                visitors.append(visitors_item)



        check: dict[str, Any] | None | Unset
        if isinstance(self.check, Unset):
            check = UNSET
        elif isinstance(self.check, FixPreview):
            check = self.check.to_dict()
        else:
            check = self.check

        was_this_right: dict[str, Any] | None | Unset
        if isinstance(self.was_this_right, Unset):
            was_this_right = UNSET
        elif isinstance(self.was_this_right, WasThisRight):
            was_this_right = self.was_this_right.to_dict()
        else:
            was_this_right = self.was_this_right

        experimental = self.experimental

        quick_check = self.quick_check


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "group": group,
            "severity": severity,
            "title": title,
            "what_happened": what_happened,
            "what_to_do": what_to_do,
            "status": status,
            "status_settable": status_settable,
            "comment": comment,
            "check_again": check_again,
            "pages": pages,
            "site_wide": site_wide,
            "struggled": struggled,
            "moment": moment,
            "fix": fix,
            "fix_withheld": fix_withheld,
            "change": change,
            "rule": rule,
            "heuristic": heuristic,
            "outside_rules": outside_rules,
            "quotes": quotes,
            "struggled_how": struggled_how,
            "joined": joined,
            "note": note,
        })
        if suggested_copy is not UNSET:
            field_dict["suggested_copy"] = suggested_copy
        if why_it_matters is not UNSET:
            field_dict["why_it_matters"] = why_it_matters
        if element is not UNSET:
            field_dict["element"] = element
        if cost is not UNSET:
            field_dict["cost"] = cost
        if visitors is not UNSET:
            field_dict["visitors"] = visitors
        if check is not UNSET:
            field_dict["check"] = check
        if was_this_right is not UNSET:
            field_dict["was_this_right"] = was_this_right
        if experimental is not UNSET:
            field_dict["experimental"] = experimental
        if quick_check is not UNSET:
            field_dict["quick_check"] = quick_check

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.change import Change # noqa: PLC0415
        from ..models.cited_rule import CitedRule # noqa: PLC0415
        from ..models.fix import Fix # noqa: PLC0415
        from ..models.fix_preview import FixPreview # noqa: PLC0415
        from ..models.issue_cost import IssueCost # noqa: PLC0415
        from ..models.issue_quote import IssueQuote # noqa: PLC0415
        from ..models.issue_struggled_how import IssueStruggledHow # noqa: PLC0415
        from ..models.issue_visitor import IssueVisitor # noqa: PLC0415
        from ..models.moment import Moment # noqa: PLC0415
        from ..models.page_ref import PageRef # noqa: PLC0415
        from ..models.struggled import Struggled # noqa: PLC0415
        from ..models.was_this_right import WasThisRight # noqa: PLC0415
        from ..models.why_it_matters import WhyItMatters # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        group = IssueGroup(d.pop("group"))




        severity = Severity(d.pop("severity"))




        title = d.pop("title")

        what_happened = d.pop("what_happened")

        what_to_do = d.pop("what_to_do")

        status = IssueStatus(d.pop("status"))




        status_settable = d.pop("status_settable")

        def _parse_comment(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        comment = _parse_comment(d.pop("comment"))


        check_again = d.pop("check_again")

        pages = []
        _pages = d.pop("pages")
        for pages_item_data in (_pages):
            pages_item = PageRef.from_dict(pages_item_data)



            pages.append(pages_item)


        site_wide = d.pop("site_wide")

        def _parse_struggled(data: object) -> None | Struggled:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                struggled_type_0 = Struggled.from_dict(data)



                return struggled_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Struggled, data)

        struggled = _parse_struggled(d.pop("struggled"))


        def _parse_moment(data: object) -> Moment | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                moment_type_0 = Moment.from_dict(data)



                return moment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Moment | None, data)

        moment = _parse_moment(d.pop("moment"))


        def _parse_fix(data: object) -> Fix | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fix_type_0 = Fix.from_dict(data)



                return fix_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Fix | None, data)

        fix = _parse_fix(d.pop("fix"))


        fix_withheld = d.pop("fix_withheld")

        def _parse_change(data: object) -> Change | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                change_type_0 = Change.from_dict(data)



                return change_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Change | None, data)

        change = _parse_change(d.pop("change"))


        def _parse_rule(data: object) -> CitedRule | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rule_type_0 = CitedRule.from_dict(data)



                return rule_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CitedRule | None, data)

        rule = _parse_rule(d.pop("rule"))


        def _parse_heuristic(data: object) -> Heuristic | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                heuristic_type_0 = Heuristic(data)



                return heuristic_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Heuristic | None, data)

        heuristic = _parse_heuristic(d.pop("heuristic"))


        outside_rules = d.pop("outside_rules")

        quotes = []
        _quotes = d.pop("quotes")
        for quotes_item_data in (_quotes):
            quotes_item = IssueQuote.from_dict(quotes_item_data)



            quotes.append(quotes_item)


        struggled_how = IssueStruggledHow.from_dict(d.pop("struggled_how"))




        joined = cast(list[str], d.pop("joined"))


        note = d.pop("note")

        def _parse_suggested_copy(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        suggested_copy = _parse_suggested_copy(d.pop("suggested_copy", UNSET))


        _why_it_matters = d.pop("why_it_matters", UNSET)
        why_it_matters: list[WhyItMatters] | Unset = UNSET
        if _why_it_matters is not UNSET:
            why_it_matters = []
            for why_it_matters_item_data in _why_it_matters:
                why_it_matters_item = WhyItMatters.from_dict(why_it_matters_item_data)



                why_it_matters.append(why_it_matters_item)


        def _parse_element(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        element = _parse_element(d.pop("element", UNSET))


        def _parse_cost(data: object) -> IssueCost | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cost_type_0 = IssueCost.from_dict(data)



                return cost_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(IssueCost | None | Unset, data)

        cost = _parse_cost(d.pop("cost", UNSET))


        _visitors = d.pop("visitors", UNSET)
        visitors: list[IssueVisitor] | Unset = UNSET
        if _visitors is not UNSET:
            visitors = []
            for visitors_item_data in _visitors:
                visitors_item = IssueVisitor.from_dict(visitors_item_data)



                visitors.append(visitors_item)


        def _parse_check(data: object) -> FixPreview | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                check_type_0 = FixPreview.from_dict(data)



                return check_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FixPreview | None | Unset, data)

        check = _parse_check(d.pop("check", UNSET))


        def _parse_was_this_right(data: object) -> None | Unset | WasThisRight:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                was_this_right_type_0 = WasThisRight.from_dict(data)



                return was_this_right_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WasThisRight, data)

        was_this_right = _parse_was_this_right(d.pop("was_this_right", UNSET))


        experimental = d.pop("experimental", UNSET)

        quick_check = d.pop("quick_check", UNSET)

        issue = cls(
            id=id,
            group=group,
            severity=severity,
            title=title,
            what_happened=what_happened,
            what_to_do=what_to_do,
            status=status,
            status_settable=status_settable,
            comment=comment,
            check_again=check_again,
            pages=pages,
            site_wide=site_wide,
            struggled=struggled,
            moment=moment,
            fix=fix,
            fix_withheld=fix_withheld,
            change=change,
            rule=rule,
            heuristic=heuristic,
            outside_rules=outside_rules,
            quotes=quotes,
            struggled_how=struggled_how,
            joined=joined,
            note=note,
            suggested_copy=suggested_copy,
            why_it_matters=why_it_matters,
            element=element,
            cost=cost,
            visitors=visitors,
            check=check,
            was_this_right=was_this_right,
            experimental=experimental,
            quick_check=quick_check,
        )


        issue.additional_properties = d
        return issue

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
