from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.identity_source import IdentitySource
from ..models.preferred_locale import PreferredLocale
from ..models.user_status import UserStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="UserMeResponseSchema")


@_attrs_define
class UserMeResponseSchema:
    """Response schema for current user information.

    Attributes:
        id (UUID): User ID
        email (str): User email
        status (UserStatus): Account status of a user.

            State machine transitions:
            - INACTIVE → ACTIVE (activate)
            - ACTIVE → INACTIVE (deactivate)
            - ACTIVE → BLOCKED (block)
            - BLOCKED → ACTIVE (unblock)
        is_superuser (bool): Whether the user is a superuser
        identity_source (IdentitySource): Where a user's identity is managed.
        full_name (None | str | Unset): User's full name
        organisation_id (int | None | Unset): Organisation ID
        job_position (None | str | Unset): User's job position
        job_activities (list[str] | Unset): User's job activities
        newsletter_consent (bool | Unset): Newsletter consent Default: False.
        developer_mode (bool | Unset): Developer mode enabled Default: False.
        preferred_locale (None | PreferredLocale | Unset): User's preferred locale for the product UI
        avatar_url (None | str | Unset): Cacheable URL to the user's avatar, or null if none is set
    """

    id: UUID
    email: str
    status: UserStatus
    is_superuser: bool
    identity_source: IdentitySource
    full_name: None | str | Unset = UNSET
    organisation_id: int | None | Unset = UNSET
    job_position: None | str | Unset = UNSET
    job_activities: list[str] | Unset = UNSET
    newsletter_consent: bool | Unset = False
    developer_mode: bool | Unset = False
    preferred_locale: None | PreferredLocale | Unset = UNSET
    avatar_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        email = self.email

        status = self.status.value

        is_superuser = self.is_superuser

        identity_source = self.identity_source.value

        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

        organisation_id: int | None | Unset
        if isinstance(self.organisation_id, Unset):
            organisation_id = UNSET
        else:
            organisation_id = self.organisation_id

        job_position: None | str | Unset
        if isinstance(self.job_position, Unset):
            job_position = UNSET
        else:
            job_position = self.job_position

        job_activities: list[str] | Unset = UNSET
        if not isinstance(self.job_activities, Unset):
            job_activities = self.job_activities

        newsletter_consent = self.newsletter_consent

        developer_mode = self.developer_mode

        preferred_locale: None | str | Unset
        if isinstance(self.preferred_locale, Unset):
            preferred_locale = UNSET
        elif isinstance(self.preferred_locale, PreferredLocale):
            preferred_locale = self.preferred_locale.value
        else:
            preferred_locale = self.preferred_locale

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "email": email,
                "status": status,
                "is_superuser": is_superuser,
                "identity_source": identity_source,
            }
        )
        if full_name is not UNSET:
            field_dict["full_name"] = full_name
        if organisation_id is not UNSET:
            field_dict["organisation_id"] = organisation_id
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
        if avatar_url is not UNSET:
            field_dict["avatar_url"] = avatar_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        email = d.pop("email")

        status = UserStatus(d.pop("status"))

        is_superuser = d.pop("is_superuser")

        identity_source = IdentitySource(d.pop("identity_source"))

        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("full_name", UNSET))

        def _parse_organisation_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        organisation_id = _parse_organisation_id(d.pop("organisation_id", UNSET))

        def _parse_job_position(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        job_position = _parse_job_position(d.pop("job_position", UNSET))

        job_activities = cast(list[str], d.pop("job_activities", UNSET))

        newsletter_consent = d.pop("newsletter_consent", UNSET)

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

        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatar_url", UNSET))

        user_me_response_schema = cls(
            id=id,
            email=email,
            status=status,
            is_superuser=is_superuser,
            identity_source=identity_source,
            full_name=full_name,
            organisation_id=organisation_id,
            job_position=job_position,
            job_activities=job_activities,
            newsletter_consent=newsletter_consent,
            developer_mode=developer_mode,
            preferred_locale=preferred_locale,
            avatar_url=avatar_url,
        )

        user_me_response_schema.additional_properties = d
        return user_me_response_schema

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
