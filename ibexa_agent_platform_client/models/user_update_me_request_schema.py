from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.preferred_locale import PreferredLocale
from ..types import UNSET, Unset

T = TypeVar("T", bound="UserUpdateMeRequestSchema")


@_attrs_define
class UserUpdateMeRequestSchema:
    """Request schema for updating current user.

    Attributes:
        full_name (None | str | Unset):
        email (None | str | Unset):
        job_position (None | str | Unset):
        job_activities (list[str] | None | Unset):
        newsletter_consent (bool | None | Unset):
        developer_mode (bool | Unset):  Default: False.
        preferred_locale (None | PreferredLocale | Unset): Must be one of the product's supported UI locales
    """

    full_name: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    job_position: None | str | Unset = UNSET
    job_activities: list[str] | None | Unset = UNSET
    newsletter_consent: bool | None | Unset = UNSET
    developer_mode: bool | Unset = False
    preferred_locale: None | PreferredLocale | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        job_position: None | str | Unset
        if isinstance(self.job_position, Unset):
            job_position = UNSET
        else:
            job_position = self.job_position

        job_activities: list[str] | None | Unset
        if isinstance(self.job_activities, Unset):
            job_activities = UNSET
        elif isinstance(self.job_activities, list):
            job_activities = self.job_activities

        else:
            job_activities = self.job_activities

        newsletter_consent: bool | None | Unset
        if isinstance(self.newsletter_consent, Unset):
            newsletter_consent = UNSET
        else:
            newsletter_consent = self.newsletter_consent

        developer_mode = self.developer_mode

        preferred_locale: None | str | Unset
        if isinstance(self.preferred_locale, Unset):
            preferred_locale = UNSET
        elif isinstance(self.preferred_locale, PreferredLocale):
            preferred_locale = self.preferred_locale.value
        else:
            preferred_locale = self.preferred_locale

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if full_name is not UNSET:
            field_dict["full_name"] = full_name
        if email is not UNSET:
            field_dict["email"] = email
        if job_position is not UNSET:
            field_dict["job_position"] = job_position
        if job_activities is not UNSET:
            field_dict["job_activities"] = job_activities
        if newsletter_consent is not UNSET:
            field_dict["newsletter_consent"] = newsletter_consent
        if developer_mode is not UNSET:
            field_dict["developer_mode"] = developer_mode
        if preferred_locale is not UNSET:
            field_dict["preferred_locale"] = preferred_locale

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("full_name", UNSET))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))

        def _parse_job_position(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        job_position = _parse_job_position(d.pop("job_position", UNSET))

        def _parse_job_activities(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                job_activities_type_0 = cast(list[str], data)

                return job_activities_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        job_activities = _parse_job_activities(d.pop("job_activities", UNSET))

        def _parse_newsletter_consent(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        newsletter_consent = _parse_newsletter_consent(
            d.pop("newsletter_consent", UNSET)
        )

        developer_mode = d.pop("developer_mode", UNSET)

        def _parse_preferred_locale(data: object) -> None | PreferredLocale | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                preferred_locale_type_0 = PreferredLocale(data)

                return preferred_locale_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PreferredLocale | Unset, data)

        preferred_locale = _parse_preferred_locale(d.pop("preferred_locale", UNSET))

        user_update_me_request_schema = cls(
            full_name=full_name,
            email=email,
            job_position=job_position,
            job_activities=job_activities,
            newsletter_consent=newsletter_consent,
            developer_mode=developer_mode,
            preferred_locale=preferred_locale,
        )

        user_update_me_request_schema.additional_properties = d
        return user_update_me_request_schema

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
