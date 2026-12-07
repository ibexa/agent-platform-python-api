from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.action_item import ActionItem


T = TypeVar("T", bound="ActionItemsBlock")


@_attrs_define
class ActionItemsBlock:
    """
    Attributes:
        type_ (Literal['action_items']):
        actions (list[ActionItem]):
        id (str | Unset):
    """

    type_: Literal["action_items"]
    actions: list[ActionItem]
    id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        actions = []
        for actions_item_data in self.actions:
            actions_item = actions_item_data.to_dict()
            actions.append(actions_item)

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "actions": actions,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.action_item import ActionItem  # noqa: PLC0415

        d = dict(src_dict)
        type_ = cast(Literal["action_items"], d.pop("type"))
        if type_ != "action_items":
            raise ValueError(f"type must match const 'action_items', got '{type_}'")

        actions = []
        _actions = d.pop("actions")
        for actions_item_data in _actions:
            actions_item = ActionItem.from_dict(actions_item_data)

            actions.append(actions_item)

        id = d.pop("id", UNSET)

        action_items_block = cls(
            type_=type_,
            actions=actions,
            id=id,
        )

        action_items_block.additional_properties = d
        return action_items_block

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
