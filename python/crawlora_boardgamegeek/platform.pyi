from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelBoardgamegeekUsersResponse = TypedDict('ModelBoardgamegeekUsersResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'username': NotRequired[str],
    'users': NotRequired[list[ModelBoardgamegeekUser]],
}, total=False)

ModelBoardgamegeekUser = TypedDict('ModelBoardgamegeekUser', {
    'adminBadges': NotRequired[list[dict[str, Any]]],
    'avatar': NotRequired[dict[str, Any]],
    'badgeUrls': NotRequired[dict[str, Any]],
    'canonical_link': NotRequired[str],
    'city': NotRequired[str],
    'country': NotRequired[str],
    'designerid': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'firstname': NotRequired[str],
    'hideName': NotRequired[bool],
    'hideSupporter': NotRequired[bool],
    'href': NotRequired[str],
    'id': NotRequired[str],
    'isocountry': NotRequired[str],
    'lastname': NotRequired[str],
    'links': NotRequired[list[ModelBoardgamegeekApilink]],
    'overtext': NotRequired[dict[str, Any]],
    'publisherid': NotRequired[int],
    'regdate': NotRequired[str],
    'state': NotRequired[str],
    'supportYears': NotRequired[list[str]],
    'type': NotRequired[str],
    'userMicrobadges': NotRequired[list[dict[str, Any]]],
    'userid': NotRequired[int],
    'username': NotRequired[str],
}, total=False)

ModelBoardgamegeekApilink = TypedDict('ModelBoardgamegeekApilink', {
    'rel': NotRequired[str],
    'uri': NotRequired[str],
}, total=False)

ModelBoardgamegeekUserResponse = TypedDict('ModelBoardgamegeekUserResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'user': NotRequired[ModelBoardgamegeekUser],
}, total=False)

ModelBoardgamegeekThreadsResponse = TypedDict('ModelBoardgamegeekThreadsResponse', {
    'count': NotRequired[int],
    'end_page': NotRequired[int],
    'fetched_at': NotRequired[str],
    'forumid': NotRequired[int],
    'forums': NotRequired[list[ModelBoardgamegeekForumRef]],
    'objectid': NotRequired[str],
    'objecttype': NotRequired[str],
    'pageid': NotRequired[int],
    'showcount': NotRequired[int],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'threads': NotRequired[list[ModelBoardgamegeekThreadSummary]],
    'total': NotRequired[int],
}, total=False)

ModelBoardgamegeekThreadSummary = TypedDict('ModelBoardgamegeekThreadSummary', {
    'forum_href': NotRequired[str],
    'forum_name': NotRequired[str],
    'forumid': NotRequired[str],
    'forumlink': NotRequired[str],
    'forumtitle': NotRequired[str],
    'forumuid': NotRequired[str],
    'frontpin': NotRequired[str],
    'hidden': NotRequired[str],
    'hidefrontpage': NotRequired[str],
    'href': NotRequired[str],
    'lastpostarticleid': NotRequired[str],
    'lastpostdate': NotRequired[str],
    'lastpostuserid': NotRequired[str],
    'lastpostusername': NotRequired[str],
    'linkname': NotRequired[str],
    'locked': NotRequired[str],
    'numposts': NotRequired[str],
    'numrecommend': NotRequired[int],
    'objecthref': NotRequired[str],
    'objectid': NotRequired[str],
    'objectlink': NotRequired[str],
    'objectname': NotRequired[str],
    'objecttype': NotRequired[str],
    'pagination': NotRequired[str],
    'pin': NotRequired[str],
    'postdate': NotRequired[str],
    'shadowthreadid': NotRequired[str],
    'subject': NotRequired[str],
    'threadid': NotRequired[str],
    'user': NotRequired[ModelBoardgamegeekUserRef],
    'userid': NotRequired[str],
}, total=False)

ModelBoardgamegeekUserRef = TypedDict('ModelBoardgamegeekUserRef', {
    'avatar': NotRequired[str],
    'avatarfile': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelBoardgamegeekForumRef = TypedDict('ModelBoardgamegeekForumRef', {
    'adminonly': NotRequired[str],
    'description': NotRequired[str],
    'displayorder': NotRequired[str],
    'forumid': NotRequired[Any],
    'geekmod': NotRequired[str],
    'groupid': NotRequired[str],
    'href': NotRequired[str],
    'lastpostdate': NotRequired[str],
    'noposting': NotRequired[str],
    'numposts': NotRequired[str],
    'numthreads': NotRequired[int],
    'objectid': NotRequired[str],
    'objecttype': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelBoardgamegeekThreadResponse = TypedDict('ModelBoardgamegeekThreadResponse', {
    'articles': NotRequired[list[ModelBoardgamegeekArticle]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'pageid': NotRequired[int],
    'per_page': NotRequired[int],
    'source_url': NotRequired[str],
    'thread': NotRequired[ModelBoardgamegeekThreadInfo],
    'total': NotRequired[int],
}, total=False)

ModelBoardgamegeekThreadInfo = TypedDict('ModelBoardgamegeekThreadInfo', {
    'blocks_ads': NotRequired[bool],
    'canonical_link': NotRequired[str],
    'creator': NotRequired[int],
    'crumbs': NotRequired[list[ModelBoardgamegeekThreadCrumb]],
    'editdate': NotRequired[str],
    'forumid': NotRequired[str],
    'forumuid': NotRequired[str],
    'frontpinned': NotRequired[bool],
    'hidden': NotRequired[bool],
    'hidefrontpage': NotRequired[bool],
    'href': NotRequired[str],
    'id': NotRequired[str],
    'links': NotRequired[list[ModelBoardgamegeekApilink]],
    'locked': NotRequired[bool],
    'numpages': NotRequired[int],
    'numposts': NotRequired[int],
    'pagesize': NotRequired[int],
    'pinned': NotRequired[bool],
    'postdate': NotRequired[str],
    'shadowthreadid': NotRequired[int],
    'source': NotRequired[dict[str, Any]],
    'subject': NotRequired[str],
    'threadid': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelBoardgamegeekThreadCrumb = TypedDict('ModelBoardgamegeekThreadCrumb', {
    'href': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelBoardgamegeekArticle = TypedDict('ModelBoardgamegeekArticle', {
    'adminStatus': NotRequired[ModelBoardgamegeekArticleAdminStatus],
    'author': NotRequired[int],
    'body': NotRequired[str],
    'bodyXml': NotRequired[str],
    'canonical_link': NotRequired[str],
    'collapsed': NotRequired[bool],
    'editdate': NotRequired[str],
    'firstPost': NotRequired[bool],
    'href': NotRequired[str],
    'id': NotRequired[str],
    'links': NotRequired[list[ModelBoardgamegeekApilink]],
    'postdate': NotRequired[str],
    'rollsCount': NotRequired[int],
    'rollsEnabled': NotRequired[bool],
    'source': NotRequired[dict[str, Any]],
    'type': NotRequired[str],
}, total=False)

ModelBoardgamegeekArticleAdminStatus = TypedDict('ModelBoardgamegeekArticleAdminStatus', {
    'stub': NotRequired[str],
    'visibility': NotRequired[str],
}, total=False)

ModelBoardgamegeekTaxonomyResponse = TypedDict('ModelBoardgamegeekTaxonomyResponse', {
    'blog_sorts': NotRequired[list[str]],
    'blogpost_sorts': NotRequired[list[str]],
    'count': NotRequired[int],
    'entity_types': NotRequired[list[str]],
    'fetched_at': NotRequired[str],
    'geeklist_categories': NotRequired[list[str]],
    'geeklist_sorts': NotRequired[list[str]],
    'hotness_object_types': NotRequired[list[str]],
    'media_file_languages': NotRequired[list[ModelBoardgamegeekLanguage]],
    'media_galleries': NotRequired[list[str]],
    'media_intervals': NotRequired[list[str]],
    'media_licenses': NotRequired[list[str]],
    'media_sorts': NotRequired[list[str]],
    'media_tags': NotRequired[list[str]],
    'media_types': NotRequired[list[str]],
    'media_video_galleries': NotRequired[list[str]],
    'media_video_languages': NotRequired[list[ModelBoardgamegeekLanguage]],
    'notes': NotRequired[list[str]],
    'object_types': NotRequired[list[ModelBoardgamegeekTaxonomyObjectType]],
    'source_url': NotRequired[str],
    'thread_sorts': NotRequired[list[str]],
    'verified_at': NotRequired[str],
}, total=False)

ModelBoardgamegeekTaxonomyObjectType = TypedDict('ModelBoardgamegeekTaxonomyObjectType', {
    'link_types': NotRequired[list[str]],
    'name': NotRequired[str],
    'subtypes': NotRequired[list[str]],
    'unverified_subtypes': NotRequired[list[str]],
}, total=False)

ModelBoardgamegeekLanguage = TypedDict('ModelBoardgamegeekLanguage', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelBoardgamegeekReviewsResponse = TypedDict('ModelBoardgamegeekReviewsResponse', {
    'count': NotRequired[int],
    'counts': NotRequired[ModelBoardgamegeekReviewCounts],
    'fetched_at': NotRequired[str],
    'hot': NotRequired[list[ModelBoardgamegeekReview]],
    'objectid': NotRequired[str],
    'objecttype': NotRequired[str],
    'recent': NotRequired[list[ModelBoardgamegeekReview]],
    'showall': NotRequired[ModelBoardgamegeekReviewShowAll],
    'source_url': NotRequired[str],
}, total=False)

ModelBoardgamegeekReviewShowAll = TypedDict('ModelBoardgamegeekReviewShowAll', {
    'forum': NotRequired[str],
    'video': NotRequired[str],
}, total=False)

ModelBoardgamegeekReview = TypedDict('ModelBoardgamegeekReview', {
    'body': NotRequired[str],
    'extvideoid': NotRequired[str],
    'featured': NotRequired[str],
    'featuredPlacementSponsored': NotRequired[Any],
    'forumid': NotRequired[str],
    'forumtitle': NotRequired[str],
    'forumuid': NotRequired[str],
    'frontpin': NotRequired[str],
    'gallery': NotRequired[str],
    'hidden': NotRequired[str],
    'hidefrontpage': NotRequired[str],
    'imageurl': NotRequired[str],
    'language': NotRequired[str],
    'languageid': NotRequired[str],
    'lastpostarticleid': NotRequired[str],
    'lastpostdate': NotRequired[str],
    'lastpostuserid': NotRequired[str],
    'linkname': NotRequired[str],
    'locked': NotRequired[str],
    'numposts': NotRequired[str],
    'numrecommend': NotRequired[Any],
    'objectid': NotRequired[str],
    'objecttype': NotRequired[str],
    'pin': NotRequired[str],
    'postdate': NotRequired[str],
    'shadowthreadid': NotRequired[str],
    'subject': NotRequired[str],
    'threadid': NotRequired[str],
    'title': NotRequired[str],
    'user': NotRequired[ModelBoardgamegeekReviewUser],
    'userid': NotRequired[str],
    'videohost': NotRequired[str],
    'videoid': NotRequired[str],
}, total=False)

ModelBoardgamegeekReviewUser = TypedDict('ModelBoardgamegeekReviewUser', {
    'avatar': NotRequired[str],
    'avatarfile': NotRequired[str],
    'avatarurl_md': NotRequired[str],
    'textreviewcount': NotRequired[int],
    'username': NotRequired[str],
    'videoreviewcount': NotRequired[int],
}, total=False)

ModelBoardgamegeekReviewCounts = TypedDict('ModelBoardgamegeekReviewCounts', {
    'thread': NotRequired[int],
    'total': NotRequired[int],
    'video': NotRequired[int],
}, total=False)

ModelBoardgamegeekRecommendationsResponse = TypedDict('ModelBoardgamegeekRecommendationsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'numrecs': NotRequired[int],
    'objectid': NotRequired[str],
    'recs': NotRequired[list[ModelBoardgamegeekRecommendation]],
    'showcount': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelBoardgamegeekRecommendation = TypedDict('ModelBoardgamegeekRecommendation', {
    'description': NotRequired[str],
    'image': NotRequired[ModelBoardgamegeekImageSet],
    'item': NotRequired[ModelBoardgamegeekItemSummary],
    'numfans': NotRequired[int],
    'numvoters': NotRequired[int],
    'rank': NotRequired[int],
    'rating': NotRequired[float],
    'topImage': NotRequired[ModelBoardgamegeekImageSet],
    'yearpublished': NotRequired[str],
}, total=False)

ModelBoardgamegeekImageSet = TypedDict('ModelBoardgamegeekImageSet', {
    'src': NotRequired[str],
    'src@2x': NotRequired[str],
}, total=False)

ModelBoardgamegeekItemSummary = TypedDict('ModelBoardgamegeekItemSummary', {
    'breadcrumbs': NotRequired[Any],
    'descriptors': NotRequired[list[ModelBoardgamegeekDescriptor]],
    'hasAngularLink': NotRequired[bool],
    'href': NotRequired[str],
    'id': NotRequired[str],
    'imageSets': NotRequired[dict[str, ModelBoardgamegeekImageSet]],
    'imageid': NotRequired[Any],
    'label': NotRequired[str],
    'labelpl': NotRequired[str],
    'name': NotRequired[str],
    'nameSortIndex': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelBoardgamegeekDescriptor = TypedDict('ModelBoardgamegeekDescriptor', {
    'displayValue': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelBoardgamegeekMediaResponse = TypedDict('ModelBoardgamegeekMediaResponse', {
    'count': NotRequired[int],
    'end_page': NotRequired[int],
    'fetched_at': NotRequired[str],
    'files': NotRequired[list[ModelBoardgamegeekFile]],
    'images': NotRequired[list[ModelBoardgamegeekImage]],
    'objectid': NotRequired[str],
    'pageid': NotRequired[int],
    'showcount': NotRequired[int],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
    'videos': NotRequired[list[ModelBoardgamegeekVideo]],
}, total=False)

ModelBoardgamegeekVideo = TypedDict('ModelBoardgamegeekVideo', {
    'description': NotRequired[str],
    'duration': NotRequired[str],
    'extvideoid': NotRequired[str],
    'featured': NotRequired[str],
    'gallery': NotRequired[str],
    'hidden': NotRequired[str],
    'href': NotRequired[str],
    'images': NotRequired[dict[str, str]],
    'language': NotRequired[str],
    'languageid': NotRequired[str],
    'numcomments': NotRequired[str],
    'numrecommend': NotRequired[int],
    'objectid': NotRequired[str],
    'objecttype': NotRequired[str],
    'postdate': NotRequired[str],
    'title': NotRequired[str],
    'user': NotRequired[ModelBoardgamegeekUserRef],
    'userid': NotRequired[str],
    'videohost': NotRequired[str],
    'videoid': NotRequired[str],
}, total=False)

ModelBoardgamegeekImage = TypedDict('ModelBoardgamegeekImage', {
    'caption': NotRequired[str],
    'href': NotRequired[str],
    'imageid': NotRequired[str],
    'imageurl': NotRequired[str],
    'imageurl@2x': NotRequired[str],
    'imageurl_lg': NotRequired[str],
    'numcomments': NotRequired[str],
    'numrecommend': NotRequired[int],
    'user': NotRequired[ModelBoardgamegeekUserRef],
}, total=False)

ModelBoardgamegeekFile = TypedDict('ModelBoardgamegeekFile', {
    'description': NotRequired[Any],
    'fileid': NotRequired[str],
    'filename': NotRequired[str],
    'filepageid': NotRequired[str],
    'href': NotRequired[str],
    'language': NotRequired[str],
    'languageid': NotRequired[str],
    'numcomments': NotRequired[str],
    'numpositive': NotRequired[str],
    'postdate': NotRequired[str],
    'size': NotRequired[str],
    'title': NotRequired[str],
    'user': NotRequired[ModelBoardgamegeekUserRef],
    'userid': NotRequired[str],
}, total=False)

ModelBoardgamegeekLinksResponse = TypedDict('ModelBoardgamegeekLinksResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[ModelBoardgamegeekLinkedItem]],
    'linktype': NotRequired[str],
    'objectid': NotRequired[str],
    'objecttype': NotRequired[str],
    'pageid': NotRequired[int],
    'showcount': NotRequired[int],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelBoardgamegeekLinkedItem = TypedDict('ModelBoardgamegeekLinkedItem', {
    'href': NotRequired[str],
    'images': NotRequired[dict[str, str]],
    'itemstate': NotRequired[str],
    'linkid': NotRequired[str],
    'links': NotRequired[Any],
    'linktype': NotRequired[str],
    'name': NotRequired[str],
    'objectid': NotRequired[str],
    'objecttype': NotRequired[str],
    'postdate': NotRequired[str],
    'rep_imageid': NotRequired[str],
    'subtype': NotRequired[str],
}, total=False)

ModelBoardgamegeekHotnessResponse = TypedDict('ModelBoardgamegeekHotnessResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[ModelBoardgamegeekHotnessItem]],
    'objecttype': NotRequired[str],
    'showcount': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelBoardgamegeekHotnessItem = TypedDict('ModelBoardgamegeekHotnessItem', {
    'delta': NotRequired[int],
    'description': NotRequired[str],
    'href': NotRequired[str],
    'id': NotRequired[str],
    'images': NotRequired[dict[str, ModelBoardgamegeekImageSet]],
    'imageurl': NotRequired[str],
    'name': NotRequired[str],
    'objectid': NotRequired[str],
    'objecttype': NotRequired[str],
    'rank': NotRequired[str],
    'rep_imageid': NotRequired[str],
    'type': NotRequired[str],
    'yearpublished': NotRequired[str],
}, total=False)

ModelBoardgamegeekGeeklistsResponse = TypedDict('ModelBoardgamegeekGeeklistsResponse', {
    'categories': NotRequired[list[ModelBoardgamegeekGeeklistCategoryFilter]],
    'category': NotRequired[str],
    'count': NotRequired[int],
    'end_page': NotRequired[int],
    'fetched_at': NotRequired[str],
    'lists': NotRequired[list[ModelBoardgamegeekGeeklistSummary]],
    'objectid': NotRequired[str],
    'objecttype': NotRequired[str],
    'pageid': NotRequired[int],
    'showcount': NotRequired[int],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelBoardgamegeekGeeklistSummary = TypedDict('ModelBoardgamegeekGeeklistSummary', {
    'href': NotRequired[str],
    'lastreplydate': NotRequired[str],
    'numitems': NotRequired[str],
    'numrecommend': NotRequired[str],
    'postdate': NotRequired[str],
    'title': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelBoardgamegeekGeeklistCategoryFilter = TypedDict('ModelBoardgamegeekGeeklistCategoryFilter', {
    'title': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelBoardgamegeekGeeklistItemsResponse = TypedDict('ModelBoardgamegeekGeeklistItemsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[ModelBoardgamegeekGeeklistItem]],
    'listid': NotRequired[str],
    'pageid': NotRequired[int],
    'per_page': NotRequired[int],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelBoardgamegeekGeeklistItem = TypedDict('ModelBoardgamegeekGeeklistItem', {
    'author': NotRequired[int],
    'body': NotRequired[str],
    'bodyXml': NotRequired[str],
    'editdate': NotRequired[str],
    'href': NotRequired[str],
    'id': NotRequired[str],
    'imageOverridden': NotRequired[bool],
    'imageid': NotRequired[Any],
    'item': NotRequired[ModelBoardgamegeekItemSummary],
    'linkedImage': NotRequired[Any],
    'links': NotRequired[list[ModelBoardgamegeekApilink]],
    'listid': NotRequired[str],
    'postdate': NotRequired[str],
    'rollsCount': NotRequired[int],
    'rollsEnabled': NotRequired[bool],
    'stats': NotRequired[ModelBoardgamegeekGeeklistItemStats],
    'type': NotRequired[str],
}, total=False)

ModelBoardgamegeekGeeklistItemStats = TypedDict('ModelBoardgamegeekGeeklistItemStats', {
    'average': NotRequired[float],
    'rank': NotRequired[int],
    'usersrated': NotRequired[int],
}, total=False)

ModelBoardgamegeekGeeklistResponse = TypedDict('ModelBoardgamegeekGeeklistResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'geeklist': NotRequired[ModelBoardgamegeekGeeklistDetail],
    'source_url': NotRequired[str],
}, total=False)

ModelBoardgamegeekGeeklistDetail = TypedDict('ModelBoardgamegeekGeeklistDetail', {
    'body': NotRequired[str],
    'bodyXml': NotRequired[str],
    'canonical_link': NotRequired[str],
    'commentsAllowed': NotRequired[bool],
    'creator': NotRequired[int],
    'domains': NotRequired[list[str]],
    'editdate': NotRequired[str],
    'href': NotRequired[str],
    'id': NotRequired[str],
    'links': NotRequired[list[ModelBoardgamegeekApilink]],
    'name': NotRequired[str],
    'ordinalDirection': NotRequired[str],
    'postdate': NotRequired[str],
    'private': NotRequired[bool],
    'publicAdditionsAllowed': NotRequired[bool],
    'sortType': NotRequired[str],
    'stealth': NotRequired[bool],
    'submitted': NotRequired[bool],
    'trade': NotRequired[bool],
    'type': NotRequired[str],
}, total=False)

ModelBoardgamegeekGameResponse = TypedDict('ModelBoardgamegeekGameResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'item': NotRequired[ModelBoardgamegeekItem],
    'schema': NotRequired[list[ModelBoardgamegeekFieldData]],
    'source_url': NotRequired[str],
    'stats': NotRequired[ModelBoardgamegeekDynamicInfo],
}, total=False)

ModelBoardgamegeekDynamicInfo = TypedDict('ModelBoardgamegeekDynamicInfo', {
    'polls': NotRequired[ModelBoardgamegeekPolls],
    'rankinfo': NotRequired[list[ModelBoardgamegeekRankInfo]],
    'relatedcounts': NotRequired[ModelBoardgamegeekRelatedCounts],
    'stats': NotRequired[ModelBoardgamegeekDynamicStats],
}, total=False)

ModelBoardgamegeekDynamicStats = TypedDict('ModelBoardgamegeekDynamicStats', {
    'average': NotRequired[str],
    'avgweight': NotRequired[str],
    'baverage': NotRequired[str],
    'numcomments': NotRequired[str],
    'numfans': NotRequired[Any],
    'numgeeklists': NotRequired[str],
    'numhasparts': NotRequired[str],
    'numowned': NotRequired[str],
    'numplays': NotRequired[Any],
    'numplays_month': NotRequired[Any],
    'numpreordered': NotRequired[str],
    'numprevowned': NotRequired[str],
    'numtrading': NotRequired[str],
    'numwanting': NotRequired[str],
    'numwantparts': NotRequired[str],
    'numwanttobuy': NotRequired[str],
    'numwanttoplay': NotRequired[str],
    'numweights': NotRequired[str],
    'numwish': NotRequired[str],
    'numwishlistcomments': NotRequired[str],
    'playmonth': NotRequired[str],
    'stddev': NotRequired[str],
    'usersrated': NotRequired[str],
    'views': NotRequired[str],
}, total=False)

ModelBoardgamegeekRelatedCounts = TypedDict('ModelBoardgamegeekRelatedCounts', {
    'blogs': NotRequired[int],
    'news': NotRequired[int],
    'podcast': NotRequired[int],
    'weblink': NotRequired[int],
}, total=False)

ModelBoardgamegeekRankInfo = TypedDict('ModelBoardgamegeekRankInfo', {
    'baverage': NotRequired[str],
    'browsesubtype': NotRequired[str],
    'prettyname': NotRequired[str],
    'rank': NotRequired[str],
    'rankobjectid': NotRequired[int],
    'rankobjecttype': NotRequired[str],
    'shortprettyname': NotRequired[str],
    'subdomain': NotRequired[str],
    'veryshortprettyname': NotRequired[str],
}, total=False)

ModelBoardgamegeekPolls = TypedDict('ModelBoardgamegeekPolls', {
    'boardgameweight': NotRequired[ModelBoardgamegeekWeightPoll],
    'languagedependence': NotRequired[str],
    'playerage': NotRequired[str],
    'subdomain': NotRequired[str],
    'userplayers': NotRequired[ModelBoardgamegeekUserPlayersPoll],
}, total=False)

ModelBoardgamegeekUserPlayersPoll = TypedDict('ModelBoardgamegeekUserPlayersPoll', {
    'best': NotRequired[list[ModelBoardgamegeekPollRange]],
    'recommended': NotRequired[list[ModelBoardgamegeekPollRange]],
    'totalvotes': NotRequired[str],
}, total=False)

ModelBoardgamegeekPollRange = TypedDict('ModelBoardgamegeekPollRange', {
    'max': NotRequired[int],
    'min': NotRequired[int],
}, total=False)

ModelBoardgamegeekWeightPoll = TypedDict('ModelBoardgamegeekWeightPoll', {
    'averageweight': NotRequired[float],
    'votes': NotRequired[str],
}, total=False)

ModelBoardgamegeekFieldData = TypedDict('ModelBoardgamegeekFieldData', {
    'alternate': NotRequired[bool],
    'chain_index': NotRequired[list[str]],
    'chain_title': NotRequired[str],
    'datatype': NotRequired[str],
    'fieldname': NotRequired[str],
    'fullcredits': NotRequired[bool],
    'keyname': NotRequired[str],
    'linktype': NotRequired[str],
    'lookup_subtype': NotRequired[str],
    'other_objecttype': NotRequired[str],
    'other_subtype': NotRequired[str],
    'primaryname': NotRequired[bool],
    'required': NotRequired[bool],
    'self_prefix': NotRequired[str],
    'title': NotRequired[str],
    'unclickable': NotRequired[bool],
}, total=False)

ModelBoardgamegeekItem = TypedDict('ModelBoardgamegeekItem', {
    'alternatename': NotRequired[str],
    'alternatenames': NotRequired[list[ModelBoardgamegeekAlternateName]],
    'alternatenamescount': NotRequired[int],
    'bggstore_product': NotRequired[Any],
    'canonical_link': NotRequired[str],
    'depth': NotRequired[str],
    'description': NotRequired[str],
    'dimensions': NotRequired[Any],
    'focus_videoid': NotRequired[str],
    'howtoplay_videoid': NotRequired[str],
    'href': NotRequired[str],
    'id': NotRequired[str],
    'imageSets': NotRequired[dict[str, ModelBoardgamegeekImageSet]],
    'imageid': NotRequired[Any],
    'imagepagehref': NotRequired[str],
    'images': NotRequired[dict[str, str]],
    'imageurl': NotRequired[str],
    'imageurl@2x': NotRequired[str],
    'instructional_videoid': NotRequired[str],
    'itemid': NotRequired[int],
    'itemstate': NotRequired[str],
    'label': NotRequired[str],
    'labelpl': NotRequired[str],
    'length': NotRequired[str],
    'linkcounts': NotRequired[dict[str, int]],
    'linkcounts_chain': NotRequired[dict[str, int]],
    'linkedname': NotRequired[str],
    'linkednameid': NotRequired[str],
    'links': NotRequired[dict[str, list[ModelBoardgamegeekLink]]],
    'maxplayers': NotRequired[str],
    'maxplaytime': NotRequired[str],
    'minage': NotRequired[str],
    'minplayers': NotRequired[str],
    'minplaytime': NotRequired[str],
    'name': NotRequired[str],
    'objectid': NotRequired[int],
    'objecttype': NotRequired[str],
    'orderenddate': NotRequired[str],
    'orderstartdate': NotRequired[str],
    'ordertype': NotRequired[Any],
    'orderurl': NotRequired[str],
    'override_rankable': NotRequired[int],
    'overridedate': NotRequired[str],
    'playthrough_videoid': NotRequired[str],
    'primaryname': NotRequired[ModelBoardgamegeekNameRef],
    'productcode': NotRequired[str],
    'promoted_ad': NotRequired[Any],
    'releasecomment': NotRequired[str],
    'releasedate': NotRequired[str],
    'releasestatus': NotRequired[Any],
    'reviews_restricted': NotRequired[int],
    'secondarynamescount': NotRequired[int],
    'short_description': NotRequired[str],
    'shortlabel': NotRequired[str],
    'shortlabelpl': NotRequired[str],
    'special_user': NotRequired[ModelBoardgamegeekUserRef],
    'subtype': NotRequired[str],
    'subtypes': NotRequired[list[str]],
    'summary_videoid': NotRequired[str],
    'targetco_url': NotRequired[str],
    'topimageurl': NotRequired[str],
    'type': NotRequired[str],
    'versioninfo': NotRequired[Any],
    'versionname': NotRequired[str],
    'walmart_id': NotRequired[str],
    'website': NotRequired[ModelBoardgamegeekWebsite],
    'weight': NotRequired[str],
    'width': NotRequired[str],
    'wiki': NotRequired[str],
    'yearpublished': NotRequired[str],
}, total=False)

ModelBoardgamegeekWebsite = TypedDict('ModelBoardgamegeekWebsite', {
    'title': NotRequired[str],
    'url': NotRequired[Any],
}, total=False)

ModelBoardgamegeekNameRef = TypedDict('ModelBoardgamegeekNameRef', {
    'name': NotRequired[str],
    'nameid': NotRequired[str],
    'primaryname': NotRequired[str],
    'sortindex': NotRequired[str],
    'translit': NotRequired[str],
}, total=False)

ModelBoardgamegeekLink = TypedDict('ModelBoardgamegeekLink', {
    'canonical_link': NotRequired[str],
    'href': NotRequired[str],
    'itemstate': NotRequired[str],
    'name': NotRequired[str],
    'objectid': NotRequired[str],
    'objecttype': NotRequired[str],
    'primarylink': NotRequired[int],
    'sortindex': NotRequired[str],
}, total=False)

ModelBoardgamegeekAlternateName = TypedDict('ModelBoardgamegeekAlternateName', {
    'name': NotRequired[str],
    'nameid': NotRequired[str],
}, total=False)

ModelBoardgamegeekEntityResponse = TypedDict('ModelBoardgamegeekEntityResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'item': NotRequired[ModelBoardgamegeekItem],
    'objecttype': NotRequired[str],
    'schema': NotRequired[list[ModelBoardgamegeekFieldData]],
    'source_url': NotRequired[str],
    'stats': NotRequired[ModelBoardgamegeekDynamicInfo],
}, total=False)

ModelBoardgamegeekCardsetsResponse = TypedDict('ModelBoardgamegeekCardsetsResponse', {
    'cardSets': NotRequired[list[ModelBoardgamegeekCardSet]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'hasBaseOrExpansionCardSets': NotRequired[bool],
    'objectid': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelBoardgamegeekCardSet = TypedDict('ModelBoardgamegeekCardSet', {
    'addon': NotRequired[bool],
    'cardTypes': NotRequired[list[ModelBoardgamegeekCardType]],
    'itemstate': NotRequired[str],
    'linkid': NotRequired[str],
    'linktype': NotRequired[str],
    'name': NotRequired[str],
    'notes': NotRequired[str],
    'objectid': NotRequired[str],
    'objecttype': NotRequired[str],
    'postdate': NotRequired[str],
    'rep_imageid': NotRequired[str],
}, total=False)

ModelBoardgamegeekCardType = TypedDict('ModelBoardgamegeekCardType', {
    'height': NotRequired[str],
    'itemstate': NotRequired[str],
    'linkid': NotRequired[str],
    'linktype': NotRequired[str],
    'name': NotRequired[str],
    'objectid': NotRequired[str],
    'objecttype': NotRequired[str],
    'postdate': NotRequired[str],
    'quantity': NotRequired[str],
    'quantity_note': NotRequired[str],
    'rep_imageid': NotRequired[str],
    'width': NotRequired[str],
}, total=False)

ModelBoardgamegeekBlogsResponse = TypedDict('ModelBoardgamegeekBlogsResponse', {
    'blogs': NotRequired[list[ModelBoardgamegeekBlog]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'operations': NotRequired[list[dict[str, Any]]],
    'pageid': NotRequired[int],
    'per_page': NotRequired[int],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelBoardgamegeekBlog = TypedDict('ModelBoardgamegeekBlog', {
    'bannerimageid': NotRequired[int],
    'canonical_link': NotRequired[str],
    'description': NotRequired[str],
    'href': NotRequired[str],
    'id': NotRequired[str],
    'images': NotRequired[dict[str, Any]],
    'logoimageid': NotRequired[int],
    'name': NotRequired[str],
    'postCount': NotRequired[int],
    'subscriptionCount': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelBoardgamegeekBlogPostsResponse = TypedDict('ModelBoardgamegeekBlogPostsResponse', {
    'bloggerid': NotRequired[str],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'posts': NotRequired[list[ModelBoardgamegeekBlogPostSummary]],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelBoardgamegeekBlogPostSummary = TypedDict('ModelBoardgamegeekBlogPostSummary', {
    'creator': NotRequired[dict[str, Any]],
    'hasAngularLink': NotRequired[bool],
    'href': NotRequired[str],
    'id': NotRequired[str],
    'imageSets': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'numreplies': NotRequired[int],
    'numthumbs': NotRequired[int],
    'parent': NotRequired[dict[str, Any]],
    'reactions': NotRequired[dict[str, Any]],
    'type': NotRequired[str],
}, total=False)

ModelBoardgamegeekBlogPostResponse = TypedDict('ModelBoardgamegeekBlogPostResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'post': NotRequired[ModelBoardgamegeekBlogPost],
    'source_url': NotRequired[str],
}, total=False)

ModelBoardgamegeekBlogPost = TypedDict('ModelBoardgamegeekBlogPost', {
    'author': NotRequired[int],
    'body': NotRequired[str],
    'bodyXml': NotRequired[str],
    'canonical_link': NotRequired[str],
    'categories': NotRequired[list[dict[str, Any]]],
    'commentsAllowed': NotRequired[bool],
    'creator': NotRequired[dict[str, Any]],
    'domains': NotRequired[list[str]],
    'editdate': NotRequired[str],
    'hasAngularLink': NotRequired[bool],
    'href': NotRequired[str],
    'id': NotRequired[str],
    'linkedItems': NotRequired[list[dict[str, Any]]],
    'links': NotRequired[list[ModelBoardgamegeekApilink]],
    'name': NotRequired[str],
    'parent': NotRequired[dict[str, Any]],
    'postdate': NotRequired[str],
    'status': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelBoardgamegeekBlogResponse = TypedDict('ModelBoardgamegeekBlogResponse', {
    'blog': NotRequired[ModelBoardgamegeekBlog],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

BoardgamegeekBlogResponse = Any
BoardgamegeekBlogParams = TypedDict('BoardgamegeekBlogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

BoardgamegeekBlogpostResponse = Any
BoardgamegeekBlogpostParams = TypedDict('BoardgamegeekBlogpostParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

BoardgamegeekBlogpostsResponse = Any
BoardgamegeekBlogpostsParams = TypedDict('BoardgamegeekBlogpostsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sort': NotRequired[Literal['recent', 'hot']],
    'bloggerid': NotRequired[int],
}, total=False)

BoardgamegeekBlogsResponse = Any
BoardgamegeekBlogsParams = TypedDict('BoardgamegeekBlogsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sort': NotRequired[Literal['active', 'recent']],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekCardsetsResponse = Any
BoardgamegeekCardsetsParams = TypedDict('BoardgamegeekCardsetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

BoardgamegeekEntityResponse = Any
BoardgamegeekEntityParams = TypedDict('BoardgamegeekEntityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['family', 'person', 'company', 'property', 'version']],
    'id': Required[str],
}, total=False)

BoardgamegeekGameResponse = Any
BoardgamegeekGameParams = TypedDict('BoardgamegeekGameParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

BoardgamegeekGeeklistResponse = Any
BoardgamegeekGeeklistParams = TypedDict('BoardgamegeekGeeklistParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

BoardgamegeekGeeklistItemsResponse = Any
BoardgamegeekGeeklistItemsParams = TypedDict('BoardgamegeekGeeklistItemsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

BoardgamegeekGeeklistsResponse = Any
BoardgamegeekGeeklistsParams = TypedDict('BoardgamegeekGeeklistsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'objecttype': NotRequired[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'objectid': Required[int],
    'category': NotRequired[Literal['all', 'trade', 'general']],
    'sort': NotRequired[Literal['hot', 'recent']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekHotnessResponse = Any
BoardgamegeekHotnessParams = TypedDict('BoardgamegeekHotnessParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'objecttype': NotRequired[Literal['thing', 'person', 'company']],
    'showcount': NotRequired[int],
}, total=False)

BoardgamegeekLinksResponse = Any
BoardgamegeekLinksParams = TypedDict('BoardgamegeekLinksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'objecttype': Required[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'objectid': Required[int],
    'linktype': Required[Literal['boardgame', 'boardgameaccessory', 'boardgameaccessoryartist', 'boardgameaccessorydesigner', 'boardgameartist', 'boardgamecategory', 'boardgamedesigner', 'boardgamedeveloper', 'boardgameeditor', 'boardgameexpansion', 'boardgamefamily', 'boardgamegraphicdesigner', 'boardgamehonor', 'boardgameinsertdesigner', 'boardgameintegration', 'boardgameissue', 'boardgameissueartist', 'boardgameissueauthor', 'boardgamemechanic', 'boardgamepublisher', 'boardgamesculptor', 'boardgamesolodesigner', 'boardgamesubdomain', 'boardgameversion', 'boardgameversionartist', 'boardgamewriter', 'cardset', 'containedin', 'contains', 'expandsboardgame', 'expandsvideogame', 'languages', 'reimplementation', 'reimplements', 'rpgartist', 'rpgdesigner', 'rpghonor', 'rpgissuearticleauthor', 'rpgissueartist', 'rpgissuedesigner', 'rpgissueproducer', 'rpgproducer', 'videogamebg', 'videogamedeveloper', 'videogameexpansion', 'videogamefranchise', 'videogamegenre', 'videogamemode', 'videogameplatform', 'videogamepublisher', 'videogameseries', 'videogametheme']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekMediaResponse = Any
BoardgamegeekMediaParams = TypedDict('BoardgamegeekMediaParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'type': NotRequired[Literal['image', 'video', 'file']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
    'sort': NotRequired[Literal['hot', 'recent']],
    'interval': NotRequired[Literal['alltime', 'today', 'twodays', 'last7', 'last30', 'year']],
    'gallery': NotRequired[Literal['all', 'game', 'person', 'creative', 'review', 'session', 'instructional', 'interview', 'unboxing', 'humor', 'other']],
    'tag': NotRequired[Literal['BoxFront', 'BoxBack', 'Components', 'Customized', 'Play', 'Miscellaneous', 'uncat']],
    'license': NotRequired[Literal['reuse', 'commercial', 'modify']],
    'languageid': NotRequired[str],
}, total=False)

BoardgamegeekRecommendationsResponse = Any
BoardgamegeekRecommendationsParams = TypedDict('BoardgamegeekRecommendationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'showcount': NotRequired[int],
}, total=False)

BoardgamegeekReviewsResponse = Any
BoardgamegeekReviewsParams = TypedDict('BoardgamegeekReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'id': Required[str],
}, total=False)

BoardgamegeekTaxonomyResponse = Any
BoardgamegeekTaxonomyParams = TypedDict('BoardgamegeekTaxonomyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

BoardgamegeekThreadResponse = Any
BoardgamegeekThreadParams = TypedDict('BoardgamegeekThreadParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekThreadsResponse = Any
BoardgamegeekThreadsParams = TypedDict('BoardgamegeekThreadsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'objecttype': NotRequired[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'objectid': Required[int],
    'forumid': NotRequired[int],
    'sort': NotRequired[Literal['hot', 'recent', 'active']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekUserResponse = Any
BoardgamegeekUserParams = TypedDict('BoardgamegeekUserParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

BoardgamegeekUsersResponse = Any
BoardgamegeekUsersParams = TypedDict('BoardgamegeekUsersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

class BoardgamegeekGroup:
    @overload
    def blog(self, **params: Unpack[BoardgamegeekBlogStreamParams]) -> BinaryIO: ...
    @overload
    def blog(self, **params: Unpack[BoardgamegeekBlogTextResponseParams]) -> str: ...
    @overload
    def blog(self, **params: Unpack[BoardgamegeekBlogDefaultParams]) -> BoardgamegeekBlogResponse: ...
    @overload
    def blogpost(self, **params: Unpack[BoardgamegeekBlogpostStreamParams]) -> BinaryIO: ...
    @overload
    def blogpost(self, **params: Unpack[BoardgamegeekBlogpostTextResponseParams]) -> str: ...
    @overload
    def blogpost(self, **params: Unpack[BoardgamegeekBlogpostDefaultParams]) -> BoardgamegeekBlogpostResponse: ...
    @overload
    def blogposts(self, **params: Unpack[BoardgamegeekBlogpostsStreamParams]) -> BinaryIO: ...
    @overload
    def blogposts(self, **params: Unpack[BoardgamegeekBlogpostsTextResponseParams]) -> str: ...
    @overload
    def blogposts(self, **params: Unpack[BoardgamegeekBlogpostsDefaultParams]) -> BoardgamegeekBlogpostsResponse: ...
    @overload
    def blogs(self, **params: Unpack[BoardgamegeekBlogsStreamParams]) -> BinaryIO: ...
    @overload
    def blogs(self, **params: Unpack[BoardgamegeekBlogsTextResponseParams]) -> str: ...
    @overload
    def blogs(self, **params: Unpack[BoardgamegeekBlogsDefaultParams]) -> BoardgamegeekBlogsResponse: ...
    @overload
    def cardsets(self, **params: Unpack[BoardgamegeekCardsetsStreamParams]) -> BinaryIO: ...
    @overload
    def cardsets(self, **params: Unpack[BoardgamegeekCardsetsTextResponseParams]) -> str: ...
    @overload
    def cardsets(self, **params: Unpack[BoardgamegeekCardsetsDefaultParams]) -> BoardgamegeekCardsetsResponse: ...
    @overload
    def entity(self, **params: Unpack[BoardgamegeekEntityStreamParams]) -> BinaryIO: ...
    @overload
    def entity(self, **params: Unpack[BoardgamegeekEntityTextResponseParams]) -> str: ...
    @overload
    def entity(self, **params: Unpack[BoardgamegeekEntityDefaultParams]) -> BoardgamegeekEntityResponse: ...
    @overload
    def game(self, **params: Unpack[BoardgamegeekGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[BoardgamegeekGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[BoardgamegeekGameDefaultParams]) -> BoardgamegeekGameResponse: ...
    @overload
    def geeklist(self, **params: Unpack[BoardgamegeekGeeklistStreamParams]) -> BinaryIO: ...
    @overload
    def geeklist(self, **params: Unpack[BoardgamegeekGeeklistTextResponseParams]) -> str: ...
    @overload
    def geeklist(self, **params: Unpack[BoardgamegeekGeeklistDefaultParams]) -> BoardgamegeekGeeklistResponse: ...
    @overload
    def geeklist_items(self, **params: Unpack[BoardgamegeekGeeklistItemsStreamParams]) -> BinaryIO: ...
    @overload
    def geeklist_items(self, **params: Unpack[BoardgamegeekGeeklistItemsTextResponseParams]) -> str: ...
    @overload
    def geeklist_items(self, **params: Unpack[BoardgamegeekGeeklistItemsDefaultParams]) -> BoardgamegeekGeeklistItemsResponse: ...
    @overload
    def geeklists(self, **params: Unpack[BoardgamegeekGeeklistsStreamParams]) -> BinaryIO: ...
    @overload
    def geeklists(self, **params: Unpack[BoardgamegeekGeeklistsTextResponseParams]) -> str: ...
    @overload
    def geeklists(self, **params: Unpack[BoardgamegeekGeeklistsDefaultParams]) -> BoardgamegeekGeeklistsResponse: ...
    @overload
    def hotness(self, **params: Unpack[BoardgamegeekHotnessStreamParams]) -> BinaryIO: ...
    @overload
    def hotness(self, **params: Unpack[BoardgamegeekHotnessTextResponseParams]) -> str: ...
    @overload
    def hotness(self, **params: Unpack[BoardgamegeekHotnessDefaultParams]) -> BoardgamegeekHotnessResponse: ...
    @overload
    def links(self, **params: Unpack[BoardgamegeekLinksStreamParams]) -> BinaryIO: ...
    @overload
    def links(self, **params: Unpack[BoardgamegeekLinksTextResponseParams]) -> str: ...
    @overload
    def links(self, **params: Unpack[BoardgamegeekLinksDefaultParams]) -> BoardgamegeekLinksResponse: ...
    @overload
    def media(self, **params: Unpack[BoardgamegeekMediaStreamParams]) -> BinaryIO: ...
    @overload
    def media(self, **params: Unpack[BoardgamegeekMediaTextResponseParams]) -> str: ...
    @overload
    def media(self, **params: Unpack[BoardgamegeekMediaDefaultParams]) -> BoardgamegeekMediaResponse: ...
    @overload
    def recommendations(self, **params: Unpack[BoardgamegeekRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    def recommendations(self, **params: Unpack[BoardgamegeekRecommendationsTextResponseParams]) -> str: ...
    @overload
    def recommendations(self, **params: Unpack[BoardgamegeekRecommendationsDefaultParams]) -> BoardgamegeekRecommendationsResponse: ...
    @overload
    def reviews(self, **params: Unpack[BoardgamegeekReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[BoardgamegeekReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[BoardgamegeekReviewsDefaultParams]) -> BoardgamegeekReviewsResponse: ...
    @overload
    def taxonomy(self, **params: Unpack[BoardgamegeekTaxonomyStreamParams]) -> BinaryIO: ...
    @overload
    def taxonomy(self, **params: Unpack[BoardgamegeekTaxonomyTextResponseParams]) -> str: ...
    @overload
    def taxonomy(self, **params: Unpack[BoardgamegeekTaxonomyDefaultParams]) -> BoardgamegeekTaxonomyResponse: ...
    @overload
    def thread(self, **params: Unpack[BoardgamegeekThreadStreamParams]) -> BinaryIO: ...
    @overload
    def thread(self, **params: Unpack[BoardgamegeekThreadTextResponseParams]) -> str: ...
    @overload
    def thread(self, **params: Unpack[BoardgamegeekThreadDefaultParams]) -> BoardgamegeekThreadResponse: ...
    @overload
    def threads(self, **params: Unpack[BoardgamegeekThreadsStreamParams]) -> BinaryIO: ...
    @overload
    def threads(self, **params: Unpack[BoardgamegeekThreadsTextResponseParams]) -> str: ...
    @overload
    def threads(self, **params: Unpack[BoardgamegeekThreadsDefaultParams]) -> BoardgamegeekThreadsResponse: ...
    @overload
    def user(self, **params: Unpack[BoardgamegeekUserStreamParams]) -> BinaryIO: ...
    @overload
    def user(self, **params: Unpack[BoardgamegeekUserTextResponseParams]) -> str: ...
    @overload
    def user(self, **params: Unpack[BoardgamegeekUserDefaultParams]) -> BoardgamegeekUserResponse: ...
    @overload
    def users(self, **params: Unpack[BoardgamegeekUsersStreamParams]) -> BinaryIO: ...
    @overload
    def users(self, **params: Unpack[BoardgamegeekUsersTextResponseParams]) -> str: ...
    @overload
    def users(self, **params: Unpack[BoardgamegeekUsersDefaultParams]) -> BoardgamegeekUsersResponse: ...

OperationId = Literal[
    'boardgamegeek-blog',
    'boardgamegeek-blogpost',
    'boardgamegeek-blogposts',
    'boardgamegeek-blogs',
    'boardgamegeek-cardsets',
    'boardgamegeek-entity',
    'boardgamegeek-game',
    'boardgamegeek-geeklist',
    'boardgamegeek-geeklist-items',
    'boardgamegeek-geeklists',
    'boardgamegeek-hotness',
    'boardgamegeek-links',
    'boardgamegeek-media',
    'boardgamegeek-recommendations',
    'boardgamegeek-reviews',
    'boardgamegeek-taxonomy',
    'boardgamegeek-thread',
    'boardgamegeek-threads',
    'boardgamegeek-user',
    'boardgamegeek-users',
]

class CrawloraClient:
    boardgamegeek: BoardgamegeekGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-blog'],
        params: BoardgamegeekBlogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekBlogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-blogpost'],
        params: BoardgamegeekBlogpostParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekBlogpostResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-blogposts'],
        params: BoardgamegeekBlogpostsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekBlogpostsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-blogs'],
        params: BoardgamegeekBlogsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekBlogsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-cardsets'],
        params: BoardgamegeekCardsetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekCardsetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-entity'],
        params: BoardgamegeekEntityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekEntityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-game'],
        params: BoardgamegeekGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekGameResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-geeklist'],
        params: BoardgamegeekGeeklistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekGeeklistResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-geeklist-items'],
        params: BoardgamegeekGeeklistItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekGeeklistItemsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-geeklists'],
        params: BoardgamegeekGeeklistsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekGeeklistsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-hotness'],
        params: BoardgamegeekHotnessParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekHotnessResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-links'],
        params: BoardgamegeekLinksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekLinksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-media'],
        params: BoardgamegeekMediaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekMediaResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-recommendations'],
        params: BoardgamegeekRecommendationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekRecommendationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-reviews'],
        params: BoardgamegeekReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-taxonomy'],
        params: BoardgamegeekTaxonomyParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekTaxonomyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-thread'],
        params: BoardgamegeekThreadParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekThreadResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-threads'],
        params: BoardgamegeekThreadsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekThreadsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-user'],
        params: BoardgamegeekUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekUserResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boardgamegeek-users'],
        params: BoardgamegeekUsersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekUsersResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-blog'],
        params: BoardgamegeekBlogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekBlogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-blogpost'],
        params: BoardgamegeekBlogpostParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekBlogpostResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-blogposts'],
        params: BoardgamegeekBlogpostsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekBlogpostsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-blogs'],
        params: BoardgamegeekBlogsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekBlogsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-cardsets'],
        params: BoardgamegeekCardsetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekCardsetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-entity'],
        params: BoardgamegeekEntityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekEntityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-game'],
        params: BoardgamegeekGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekGameResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-geeklist'],
        params: BoardgamegeekGeeklistParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekGeeklistResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-geeklist-items'],
        params: BoardgamegeekGeeklistItemsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekGeeklistItemsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-geeklists'],
        params: BoardgamegeekGeeklistsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekGeeklistsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-hotness'],
        params: BoardgamegeekHotnessParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekHotnessResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-links'],
        params: BoardgamegeekLinksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekLinksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-media'],
        params: BoardgamegeekMediaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekMediaResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-recommendations'],
        params: BoardgamegeekRecommendationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekRecommendationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-reviews'],
        params: BoardgamegeekReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-taxonomy'],
        params: BoardgamegeekTaxonomyParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekTaxonomyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-thread'],
        params: BoardgamegeekThreadParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekThreadResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-threads'],
        params: BoardgamegeekThreadsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekThreadsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-user'],
        params: BoardgamegeekUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekUserResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boardgamegeek-users'],
        params: BoardgamegeekUsersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoardgamegeekUsersResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class BoardGameGeekClient(CrawloraClient):
    def __enter__(self) -> BoardGameGeekClient: ...
    @overload
    def blog(self, **params: Unpack[BoardgamegeekBlogStreamParams]) -> BinaryIO: ...
    @overload
    def blog(self, **params: Unpack[BoardgamegeekBlogTextResponseParams]) -> str: ...
    @overload
    def blog(self, **params: Unpack[BoardgamegeekBlogDefaultParams]) -> BoardgamegeekBlogResponse: ...
    @overload
    def blogpost(self, **params: Unpack[BoardgamegeekBlogpostStreamParams]) -> BinaryIO: ...
    @overload
    def blogpost(self, **params: Unpack[BoardgamegeekBlogpostTextResponseParams]) -> str: ...
    @overload
    def blogpost(self, **params: Unpack[BoardgamegeekBlogpostDefaultParams]) -> BoardgamegeekBlogpostResponse: ...
    @overload
    def blogposts(self, **params: Unpack[BoardgamegeekBlogpostsStreamParams]) -> BinaryIO: ...
    @overload
    def blogposts(self, **params: Unpack[BoardgamegeekBlogpostsTextResponseParams]) -> str: ...
    @overload
    def blogposts(self, **params: Unpack[BoardgamegeekBlogpostsDefaultParams]) -> BoardgamegeekBlogpostsResponse: ...
    @overload
    def blogs(self, **params: Unpack[BoardgamegeekBlogsStreamParams]) -> BinaryIO: ...
    @overload
    def blogs(self, **params: Unpack[BoardgamegeekBlogsTextResponseParams]) -> str: ...
    @overload
    def blogs(self, **params: Unpack[BoardgamegeekBlogsDefaultParams]) -> BoardgamegeekBlogsResponse: ...
    @overload
    def cardsets(self, **params: Unpack[BoardgamegeekCardsetsStreamParams]) -> BinaryIO: ...
    @overload
    def cardsets(self, **params: Unpack[BoardgamegeekCardsetsTextResponseParams]) -> str: ...
    @overload
    def cardsets(self, **params: Unpack[BoardgamegeekCardsetsDefaultParams]) -> BoardgamegeekCardsetsResponse: ...
    @overload
    def entity(self, **params: Unpack[BoardgamegeekEntityStreamParams]) -> BinaryIO: ...
    @overload
    def entity(self, **params: Unpack[BoardgamegeekEntityTextResponseParams]) -> str: ...
    @overload
    def entity(self, **params: Unpack[BoardgamegeekEntityDefaultParams]) -> BoardgamegeekEntityResponse: ...
    @overload
    def game(self, **params: Unpack[BoardgamegeekGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[BoardgamegeekGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[BoardgamegeekGameDefaultParams]) -> BoardgamegeekGameResponse: ...
    @overload
    def geeklist(self, **params: Unpack[BoardgamegeekGeeklistStreamParams]) -> BinaryIO: ...
    @overload
    def geeklist(self, **params: Unpack[BoardgamegeekGeeklistTextResponseParams]) -> str: ...
    @overload
    def geeklist(self, **params: Unpack[BoardgamegeekGeeklistDefaultParams]) -> BoardgamegeekGeeklistResponse: ...
    @overload
    def geeklist_items(self, **params: Unpack[BoardgamegeekGeeklistItemsStreamParams]) -> BinaryIO: ...
    @overload
    def geeklist_items(self, **params: Unpack[BoardgamegeekGeeklistItemsTextResponseParams]) -> str: ...
    @overload
    def geeklist_items(self, **params: Unpack[BoardgamegeekGeeklistItemsDefaultParams]) -> BoardgamegeekGeeklistItemsResponse: ...
    @overload
    def geeklists(self, **params: Unpack[BoardgamegeekGeeklistsStreamParams]) -> BinaryIO: ...
    @overload
    def geeklists(self, **params: Unpack[BoardgamegeekGeeklistsTextResponseParams]) -> str: ...
    @overload
    def geeklists(self, **params: Unpack[BoardgamegeekGeeklistsDefaultParams]) -> BoardgamegeekGeeklistsResponse: ...
    @overload
    def hotness(self, **params: Unpack[BoardgamegeekHotnessStreamParams]) -> BinaryIO: ...
    @overload
    def hotness(self, **params: Unpack[BoardgamegeekHotnessTextResponseParams]) -> str: ...
    @overload
    def hotness(self, **params: Unpack[BoardgamegeekHotnessDefaultParams]) -> BoardgamegeekHotnessResponse: ...
    @overload
    def links(self, **params: Unpack[BoardgamegeekLinksStreamParams]) -> BinaryIO: ...
    @overload
    def links(self, **params: Unpack[BoardgamegeekLinksTextResponseParams]) -> str: ...
    @overload
    def links(self, **params: Unpack[BoardgamegeekLinksDefaultParams]) -> BoardgamegeekLinksResponse: ...
    @overload
    def media(self, **params: Unpack[BoardgamegeekMediaStreamParams]) -> BinaryIO: ...
    @overload
    def media(self, **params: Unpack[BoardgamegeekMediaTextResponseParams]) -> str: ...
    @overload
    def media(self, **params: Unpack[BoardgamegeekMediaDefaultParams]) -> BoardgamegeekMediaResponse: ...
    @overload
    def recommendations(self, **params: Unpack[BoardgamegeekRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    def recommendations(self, **params: Unpack[BoardgamegeekRecommendationsTextResponseParams]) -> str: ...
    @overload
    def recommendations(self, **params: Unpack[BoardgamegeekRecommendationsDefaultParams]) -> BoardgamegeekRecommendationsResponse: ...
    @overload
    def reviews(self, **params: Unpack[BoardgamegeekReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[BoardgamegeekReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[BoardgamegeekReviewsDefaultParams]) -> BoardgamegeekReviewsResponse: ...
    @overload
    def taxonomy(self, **params: Unpack[BoardgamegeekTaxonomyStreamParams]) -> BinaryIO: ...
    @overload
    def taxonomy(self, **params: Unpack[BoardgamegeekTaxonomyTextResponseParams]) -> str: ...
    @overload
    def taxonomy(self, **params: Unpack[BoardgamegeekTaxonomyDefaultParams]) -> BoardgamegeekTaxonomyResponse: ...
    @overload
    def thread(self, **params: Unpack[BoardgamegeekThreadStreamParams]) -> BinaryIO: ...
    @overload
    def thread(self, **params: Unpack[BoardgamegeekThreadTextResponseParams]) -> str: ...
    @overload
    def thread(self, **params: Unpack[BoardgamegeekThreadDefaultParams]) -> BoardgamegeekThreadResponse: ...
    @overload
    def threads(self, **params: Unpack[BoardgamegeekThreadsStreamParams]) -> BinaryIO: ...
    @overload
    def threads(self, **params: Unpack[BoardgamegeekThreadsTextResponseParams]) -> str: ...
    @overload
    def threads(self, **params: Unpack[BoardgamegeekThreadsDefaultParams]) -> BoardgamegeekThreadsResponse: ...
    @overload
    def user(self, **params: Unpack[BoardgamegeekUserStreamParams]) -> BinaryIO: ...
    @overload
    def user(self, **params: Unpack[BoardgamegeekUserTextResponseParams]) -> str: ...
    @overload
    def user(self, **params: Unpack[BoardgamegeekUserDefaultParams]) -> BoardgamegeekUserResponse: ...
    @overload
    def users(self, **params: Unpack[BoardgamegeekUsersStreamParams]) -> BinaryIO: ...
    @overload
    def users(self, **params: Unpack[BoardgamegeekUsersTextResponseParams]) -> str: ...
    @overload
    def users(self, **params: Unpack[BoardgamegeekUsersDefaultParams]) -> BoardgamegeekUsersResponse: ...

class AsyncBoardGameGeekClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncBoardGameGeekClient: ...
    boardgamegeek: _AsyncBoardgamegeekGroup
    @overload
    async def blog(self, **params: Unpack[BoardgamegeekBlogStreamParams]) -> BinaryIO: ...
    @overload
    async def blog(self, **params: Unpack[BoardgamegeekBlogTextResponseParams]) -> str: ...
    @overload
    async def blog(self, **params: Unpack[BoardgamegeekBlogDefaultParams]) -> BoardgamegeekBlogResponse: ...
    @overload
    async def blogpost(self, **params: Unpack[BoardgamegeekBlogpostStreamParams]) -> BinaryIO: ...
    @overload
    async def blogpost(self, **params: Unpack[BoardgamegeekBlogpostTextResponseParams]) -> str: ...
    @overload
    async def blogpost(self, **params: Unpack[BoardgamegeekBlogpostDefaultParams]) -> BoardgamegeekBlogpostResponse: ...
    @overload
    async def blogposts(self, **params: Unpack[BoardgamegeekBlogpostsStreamParams]) -> BinaryIO: ...
    @overload
    async def blogposts(self, **params: Unpack[BoardgamegeekBlogpostsTextResponseParams]) -> str: ...
    @overload
    async def blogposts(self, **params: Unpack[BoardgamegeekBlogpostsDefaultParams]) -> BoardgamegeekBlogpostsResponse: ...
    @overload
    async def blogs(self, **params: Unpack[BoardgamegeekBlogsStreamParams]) -> BinaryIO: ...
    @overload
    async def blogs(self, **params: Unpack[BoardgamegeekBlogsTextResponseParams]) -> str: ...
    @overload
    async def blogs(self, **params: Unpack[BoardgamegeekBlogsDefaultParams]) -> BoardgamegeekBlogsResponse: ...
    @overload
    async def cardsets(self, **params: Unpack[BoardgamegeekCardsetsStreamParams]) -> BinaryIO: ...
    @overload
    async def cardsets(self, **params: Unpack[BoardgamegeekCardsetsTextResponseParams]) -> str: ...
    @overload
    async def cardsets(self, **params: Unpack[BoardgamegeekCardsetsDefaultParams]) -> BoardgamegeekCardsetsResponse: ...
    @overload
    async def entity(self, **params: Unpack[BoardgamegeekEntityStreamParams]) -> BinaryIO: ...
    @overload
    async def entity(self, **params: Unpack[BoardgamegeekEntityTextResponseParams]) -> str: ...
    @overload
    async def entity(self, **params: Unpack[BoardgamegeekEntityDefaultParams]) -> BoardgamegeekEntityResponse: ...
    @overload
    async def game(self, **params: Unpack[BoardgamegeekGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[BoardgamegeekGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[BoardgamegeekGameDefaultParams]) -> BoardgamegeekGameResponse: ...
    @overload
    async def geeklist(self, **params: Unpack[BoardgamegeekGeeklistStreamParams]) -> BinaryIO: ...
    @overload
    async def geeklist(self, **params: Unpack[BoardgamegeekGeeklistTextResponseParams]) -> str: ...
    @overload
    async def geeklist(self, **params: Unpack[BoardgamegeekGeeklistDefaultParams]) -> BoardgamegeekGeeklistResponse: ...
    @overload
    async def geeklist_items(self, **params: Unpack[BoardgamegeekGeeklistItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def geeklist_items(self, **params: Unpack[BoardgamegeekGeeklistItemsTextResponseParams]) -> str: ...
    @overload
    async def geeklist_items(self, **params: Unpack[BoardgamegeekGeeklistItemsDefaultParams]) -> BoardgamegeekGeeklistItemsResponse: ...
    @overload
    async def geeklists(self, **params: Unpack[BoardgamegeekGeeklistsStreamParams]) -> BinaryIO: ...
    @overload
    async def geeklists(self, **params: Unpack[BoardgamegeekGeeklistsTextResponseParams]) -> str: ...
    @overload
    async def geeklists(self, **params: Unpack[BoardgamegeekGeeklistsDefaultParams]) -> BoardgamegeekGeeklistsResponse: ...
    @overload
    async def hotness(self, **params: Unpack[BoardgamegeekHotnessStreamParams]) -> BinaryIO: ...
    @overload
    async def hotness(self, **params: Unpack[BoardgamegeekHotnessTextResponseParams]) -> str: ...
    @overload
    async def hotness(self, **params: Unpack[BoardgamegeekHotnessDefaultParams]) -> BoardgamegeekHotnessResponse: ...
    @overload
    async def links(self, **params: Unpack[BoardgamegeekLinksStreamParams]) -> BinaryIO: ...
    @overload
    async def links(self, **params: Unpack[BoardgamegeekLinksTextResponseParams]) -> str: ...
    @overload
    async def links(self, **params: Unpack[BoardgamegeekLinksDefaultParams]) -> BoardgamegeekLinksResponse: ...
    @overload
    async def media(self, **params: Unpack[BoardgamegeekMediaStreamParams]) -> BinaryIO: ...
    @overload
    async def media(self, **params: Unpack[BoardgamegeekMediaTextResponseParams]) -> str: ...
    @overload
    async def media(self, **params: Unpack[BoardgamegeekMediaDefaultParams]) -> BoardgamegeekMediaResponse: ...
    @overload
    async def recommendations(self, **params: Unpack[BoardgamegeekRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    async def recommendations(self, **params: Unpack[BoardgamegeekRecommendationsTextResponseParams]) -> str: ...
    @overload
    async def recommendations(self, **params: Unpack[BoardgamegeekRecommendationsDefaultParams]) -> BoardgamegeekRecommendationsResponse: ...
    @overload
    async def reviews(self, **params: Unpack[BoardgamegeekReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[BoardgamegeekReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[BoardgamegeekReviewsDefaultParams]) -> BoardgamegeekReviewsResponse: ...
    @overload
    async def taxonomy(self, **params: Unpack[BoardgamegeekTaxonomyStreamParams]) -> BinaryIO: ...
    @overload
    async def taxonomy(self, **params: Unpack[BoardgamegeekTaxonomyTextResponseParams]) -> str: ...
    @overload
    async def taxonomy(self, **params: Unpack[BoardgamegeekTaxonomyDefaultParams]) -> BoardgamegeekTaxonomyResponse: ...
    @overload
    async def thread(self, **params: Unpack[BoardgamegeekThreadStreamParams]) -> BinaryIO: ...
    @overload
    async def thread(self, **params: Unpack[BoardgamegeekThreadTextResponseParams]) -> str: ...
    @overload
    async def thread(self, **params: Unpack[BoardgamegeekThreadDefaultParams]) -> BoardgamegeekThreadResponse: ...
    @overload
    async def threads(self, **params: Unpack[BoardgamegeekThreadsStreamParams]) -> BinaryIO: ...
    @overload
    async def threads(self, **params: Unpack[BoardgamegeekThreadsTextResponseParams]) -> str: ...
    @overload
    async def threads(self, **params: Unpack[BoardgamegeekThreadsDefaultParams]) -> BoardgamegeekThreadsResponse: ...
    @overload
    async def user(self, **params: Unpack[BoardgamegeekUserStreamParams]) -> BinaryIO: ...
    @overload
    async def user(self, **params: Unpack[BoardgamegeekUserTextResponseParams]) -> str: ...
    @overload
    async def user(self, **params: Unpack[BoardgamegeekUserDefaultParams]) -> BoardgamegeekUserResponse: ...
    @overload
    async def users(self, **params: Unpack[BoardgamegeekUsersStreamParams]) -> BinaryIO: ...
    @overload
    async def users(self, **params: Unpack[BoardgamegeekUsersTextResponseParams]) -> str: ...
    @overload
    async def users(self, **params: Unpack[BoardgamegeekUsersDefaultParams]) -> BoardgamegeekUsersResponse: ...

class _AsyncBoardgamegeekGroup:
    @overload
    async def blog(self, **params: Unpack[BoardgamegeekBlogStreamParams]) -> BinaryIO: ...
    @overload
    async def blog(self, **params: Unpack[BoardgamegeekBlogTextResponseParams]) -> str: ...
    @overload
    async def blog(self, **params: Unpack[BoardgamegeekBlogDefaultParams]) -> BoardgamegeekBlogResponse: ...
    @overload
    async def blogpost(self, **params: Unpack[BoardgamegeekBlogpostStreamParams]) -> BinaryIO: ...
    @overload
    async def blogpost(self, **params: Unpack[BoardgamegeekBlogpostTextResponseParams]) -> str: ...
    @overload
    async def blogpost(self, **params: Unpack[BoardgamegeekBlogpostDefaultParams]) -> BoardgamegeekBlogpostResponse: ...
    @overload
    async def blogposts(self, **params: Unpack[BoardgamegeekBlogpostsStreamParams]) -> BinaryIO: ...
    @overload
    async def blogposts(self, **params: Unpack[BoardgamegeekBlogpostsTextResponseParams]) -> str: ...
    @overload
    async def blogposts(self, **params: Unpack[BoardgamegeekBlogpostsDefaultParams]) -> BoardgamegeekBlogpostsResponse: ...
    @overload
    async def blogs(self, **params: Unpack[BoardgamegeekBlogsStreamParams]) -> BinaryIO: ...
    @overload
    async def blogs(self, **params: Unpack[BoardgamegeekBlogsTextResponseParams]) -> str: ...
    @overload
    async def blogs(self, **params: Unpack[BoardgamegeekBlogsDefaultParams]) -> BoardgamegeekBlogsResponse: ...
    @overload
    async def cardsets(self, **params: Unpack[BoardgamegeekCardsetsStreamParams]) -> BinaryIO: ...
    @overload
    async def cardsets(self, **params: Unpack[BoardgamegeekCardsetsTextResponseParams]) -> str: ...
    @overload
    async def cardsets(self, **params: Unpack[BoardgamegeekCardsetsDefaultParams]) -> BoardgamegeekCardsetsResponse: ...
    @overload
    async def entity(self, **params: Unpack[BoardgamegeekEntityStreamParams]) -> BinaryIO: ...
    @overload
    async def entity(self, **params: Unpack[BoardgamegeekEntityTextResponseParams]) -> str: ...
    @overload
    async def entity(self, **params: Unpack[BoardgamegeekEntityDefaultParams]) -> BoardgamegeekEntityResponse: ...
    @overload
    async def game(self, **params: Unpack[BoardgamegeekGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[BoardgamegeekGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[BoardgamegeekGameDefaultParams]) -> BoardgamegeekGameResponse: ...
    @overload
    async def geeklist(self, **params: Unpack[BoardgamegeekGeeklistStreamParams]) -> BinaryIO: ...
    @overload
    async def geeklist(self, **params: Unpack[BoardgamegeekGeeklistTextResponseParams]) -> str: ...
    @overload
    async def geeklist(self, **params: Unpack[BoardgamegeekGeeklistDefaultParams]) -> BoardgamegeekGeeklistResponse: ...
    @overload
    async def geeklist_items(self, **params: Unpack[BoardgamegeekGeeklistItemsStreamParams]) -> BinaryIO: ...
    @overload
    async def geeklist_items(self, **params: Unpack[BoardgamegeekGeeklistItemsTextResponseParams]) -> str: ...
    @overload
    async def geeklist_items(self, **params: Unpack[BoardgamegeekGeeklistItemsDefaultParams]) -> BoardgamegeekGeeklistItemsResponse: ...
    @overload
    async def geeklists(self, **params: Unpack[BoardgamegeekGeeklistsStreamParams]) -> BinaryIO: ...
    @overload
    async def geeklists(self, **params: Unpack[BoardgamegeekGeeklistsTextResponseParams]) -> str: ...
    @overload
    async def geeklists(self, **params: Unpack[BoardgamegeekGeeklistsDefaultParams]) -> BoardgamegeekGeeklistsResponse: ...
    @overload
    async def hotness(self, **params: Unpack[BoardgamegeekHotnessStreamParams]) -> BinaryIO: ...
    @overload
    async def hotness(self, **params: Unpack[BoardgamegeekHotnessTextResponseParams]) -> str: ...
    @overload
    async def hotness(self, **params: Unpack[BoardgamegeekHotnessDefaultParams]) -> BoardgamegeekHotnessResponse: ...
    @overload
    async def links(self, **params: Unpack[BoardgamegeekLinksStreamParams]) -> BinaryIO: ...
    @overload
    async def links(self, **params: Unpack[BoardgamegeekLinksTextResponseParams]) -> str: ...
    @overload
    async def links(self, **params: Unpack[BoardgamegeekLinksDefaultParams]) -> BoardgamegeekLinksResponse: ...
    @overload
    async def media(self, **params: Unpack[BoardgamegeekMediaStreamParams]) -> BinaryIO: ...
    @overload
    async def media(self, **params: Unpack[BoardgamegeekMediaTextResponseParams]) -> str: ...
    @overload
    async def media(self, **params: Unpack[BoardgamegeekMediaDefaultParams]) -> BoardgamegeekMediaResponse: ...
    @overload
    async def recommendations(self, **params: Unpack[BoardgamegeekRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    async def recommendations(self, **params: Unpack[BoardgamegeekRecommendationsTextResponseParams]) -> str: ...
    @overload
    async def recommendations(self, **params: Unpack[BoardgamegeekRecommendationsDefaultParams]) -> BoardgamegeekRecommendationsResponse: ...
    @overload
    async def reviews(self, **params: Unpack[BoardgamegeekReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[BoardgamegeekReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[BoardgamegeekReviewsDefaultParams]) -> BoardgamegeekReviewsResponse: ...
    @overload
    async def taxonomy(self, **params: Unpack[BoardgamegeekTaxonomyStreamParams]) -> BinaryIO: ...
    @overload
    async def taxonomy(self, **params: Unpack[BoardgamegeekTaxonomyTextResponseParams]) -> str: ...
    @overload
    async def taxonomy(self, **params: Unpack[BoardgamegeekTaxonomyDefaultParams]) -> BoardgamegeekTaxonomyResponse: ...
    @overload
    async def thread(self, **params: Unpack[BoardgamegeekThreadStreamParams]) -> BinaryIO: ...
    @overload
    async def thread(self, **params: Unpack[BoardgamegeekThreadTextResponseParams]) -> str: ...
    @overload
    async def thread(self, **params: Unpack[BoardgamegeekThreadDefaultParams]) -> BoardgamegeekThreadResponse: ...
    @overload
    async def threads(self, **params: Unpack[BoardgamegeekThreadsStreamParams]) -> BinaryIO: ...
    @overload
    async def threads(self, **params: Unpack[BoardgamegeekThreadsTextResponseParams]) -> str: ...
    @overload
    async def threads(self, **params: Unpack[BoardgamegeekThreadsDefaultParams]) -> BoardgamegeekThreadsResponse: ...
    @overload
    async def user(self, **params: Unpack[BoardgamegeekUserStreamParams]) -> BinaryIO: ...
    @overload
    async def user(self, **params: Unpack[BoardgamegeekUserTextResponseParams]) -> str: ...
    @overload
    async def user(self, **params: Unpack[BoardgamegeekUserDefaultParams]) -> BoardgamegeekUserResponse: ...
    @overload
    async def users(self, **params: Unpack[BoardgamegeekUsersStreamParams]) -> BinaryIO: ...
    @overload
    async def users(self, **params: Unpack[BoardgamegeekUsersTextResponseParams]) -> str: ...
    @overload
    async def users(self, **params: Unpack[BoardgamegeekUsersDefaultParams]) -> BoardgamegeekUsersResponse: ...

BoardgamegeekBlogDefaultParams = TypedDict('BoardgamegeekBlogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

BoardgamegeekBlogTextResponseParams = TypedDict('BoardgamegeekBlogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

BoardgamegeekBlogStreamParams = TypedDict('BoardgamegeekBlogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

BoardgamegeekBlogpostDefaultParams = TypedDict('BoardgamegeekBlogpostDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

BoardgamegeekBlogpostTextResponseParams = TypedDict('BoardgamegeekBlogpostTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

BoardgamegeekBlogpostStreamParams = TypedDict('BoardgamegeekBlogpostStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

BoardgamegeekBlogpostsDefaultParams = TypedDict('BoardgamegeekBlogpostsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sort': NotRequired[Literal['recent', 'hot']],
    'bloggerid': NotRequired[int],
}, total=False)

BoardgamegeekBlogpostsTextResponseParams = TypedDict('BoardgamegeekBlogpostsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sort': NotRequired[Literal['recent', 'hot']],
    'bloggerid': NotRequired[int],
}, total=False)

BoardgamegeekBlogpostsStreamParams = TypedDict('BoardgamegeekBlogpostsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sort': NotRequired[Literal['recent', 'hot']],
    'bloggerid': NotRequired[int],
}, total=False)

BoardgamegeekBlogsDefaultParams = TypedDict('BoardgamegeekBlogsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sort': NotRequired[Literal['active', 'recent']],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekBlogsTextResponseParams = TypedDict('BoardgamegeekBlogsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sort': NotRequired[Literal['active', 'recent']],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekBlogsStreamParams = TypedDict('BoardgamegeekBlogsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sort': NotRequired[Literal['active', 'recent']],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekCardsetsDefaultParams = TypedDict('BoardgamegeekCardsetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

BoardgamegeekCardsetsTextResponseParams = TypedDict('BoardgamegeekCardsetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

BoardgamegeekCardsetsStreamParams = TypedDict('BoardgamegeekCardsetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

BoardgamegeekEntityDefaultParams = TypedDict('BoardgamegeekEntityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['family', 'person', 'company', 'property', 'version']],
    'id': Required[str],
}, total=False)

BoardgamegeekEntityTextResponseParams = TypedDict('BoardgamegeekEntityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['family', 'person', 'company', 'property', 'version']],
    'id': Required[str],
}, total=False)

BoardgamegeekEntityStreamParams = TypedDict('BoardgamegeekEntityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['family', 'person', 'company', 'property', 'version']],
    'id': Required[str],
}, total=False)

BoardgamegeekGameDefaultParams = TypedDict('BoardgamegeekGameDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

BoardgamegeekGameTextResponseParams = TypedDict('BoardgamegeekGameTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

BoardgamegeekGameStreamParams = TypedDict('BoardgamegeekGameStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

BoardgamegeekGeeklistDefaultParams = TypedDict('BoardgamegeekGeeklistDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

BoardgamegeekGeeklistTextResponseParams = TypedDict('BoardgamegeekGeeklistTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

BoardgamegeekGeeklistStreamParams = TypedDict('BoardgamegeekGeeklistStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

BoardgamegeekGeeklistItemsDefaultParams = TypedDict('BoardgamegeekGeeklistItemsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

BoardgamegeekGeeklistItemsTextResponseParams = TypedDict('BoardgamegeekGeeklistItemsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

BoardgamegeekGeeklistItemsStreamParams = TypedDict('BoardgamegeekGeeklistItemsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'page': NotRequired[int],
}, total=False)

BoardgamegeekGeeklistsDefaultParams = TypedDict('BoardgamegeekGeeklistsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'objecttype': NotRequired[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'objectid': Required[int],
    'category': NotRequired[Literal['all', 'trade', 'general']],
    'sort': NotRequired[Literal['hot', 'recent']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekGeeklistsTextResponseParams = TypedDict('BoardgamegeekGeeklistsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'objecttype': NotRequired[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'objectid': Required[int],
    'category': NotRequired[Literal['all', 'trade', 'general']],
    'sort': NotRequired[Literal['hot', 'recent']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekGeeklistsStreamParams = TypedDict('BoardgamegeekGeeklistsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'objecttype': NotRequired[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'objectid': Required[int],
    'category': NotRequired[Literal['all', 'trade', 'general']],
    'sort': NotRequired[Literal['hot', 'recent']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekHotnessDefaultParams = TypedDict('BoardgamegeekHotnessDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'objecttype': NotRequired[Literal['thing', 'person', 'company']],
    'showcount': NotRequired[int],
}, total=False)

BoardgamegeekHotnessTextResponseParams = TypedDict('BoardgamegeekHotnessTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'objecttype': NotRequired[Literal['thing', 'person', 'company']],
    'showcount': NotRequired[int],
}, total=False)

BoardgamegeekHotnessStreamParams = TypedDict('BoardgamegeekHotnessStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'objecttype': NotRequired[Literal['thing', 'person', 'company']],
    'showcount': NotRequired[int],
}, total=False)

BoardgamegeekLinksDefaultParams = TypedDict('BoardgamegeekLinksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'objecttype': Required[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'objectid': Required[int],
    'linktype': Required[Literal['boardgame', 'boardgameaccessory', 'boardgameaccessoryartist', 'boardgameaccessorydesigner', 'boardgameartist', 'boardgamecategory', 'boardgamedesigner', 'boardgamedeveloper', 'boardgameeditor', 'boardgameexpansion', 'boardgamefamily', 'boardgamegraphicdesigner', 'boardgamehonor', 'boardgameinsertdesigner', 'boardgameintegration', 'boardgameissue', 'boardgameissueartist', 'boardgameissueauthor', 'boardgamemechanic', 'boardgamepublisher', 'boardgamesculptor', 'boardgamesolodesigner', 'boardgamesubdomain', 'boardgameversion', 'boardgameversionartist', 'boardgamewriter', 'cardset', 'containedin', 'contains', 'expandsboardgame', 'expandsvideogame', 'languages', 'reimplementation', 'reimplements', 'rpgartist', 'rpgdesigner', 'rpghonor', 'rpgissuearticleauthor', 'rpgissueartist', 'rpgissuedesigner', 'rpgissueproducer', 'rpgproducer', 'videogamebg', 'videogamedeveloper', 'videogameexpansion', 'videogamefranchise', 'videogamegenre', 'videogamemode', 'videogameplatform', 'videogamepublisher', 'videogameseries', 'videogametheme']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekLinksTextResponseParams = TypedDict('BoardgamegeekLinksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'objecttype': Required[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'objectid': Required[int],
    'linktype': Required[Literal['boardgame', 'boardgameaccessory', 'boardgameaccessoryartist', 'boardgameaccessorydesigner', 'boardgameartist', 'boardgamecategory', 'boardgamedesigner', 'boardgamedeveloper', 'boardgameeditor', 'boardgameexpansion', 'boardgamefamily', 'boardgamegraphicdesigner', 'boardgamehonor', 'boardgameinsertdesigner', 'boardgameintegration', 'boardgameissue', 'boardgameissueartist', 'boardgameissueauthor', 'boardgamemechanic', 'boardgamepublisher', 'boardgamesculptor', 'boardgamesolodesigner', 'boardgamesubdomain', 'boardgameversion', 'boardgameversionartist', 'boardgamewriter', 'cardset', 'containedin', 'contains', 'expandsboardgame', 'expandsvideogame', 'languages', 'reimplementation', 'reimplements', 'rpgartist', 'rpgdesigner', 'rpghonor', 'rpgissuearticleauthor', 'rpgissueartist', 'rpgissuedesigner', 'rpgissueproducer', 'rpgproducer', 'videogamebg', 'videogamedeveloper', 'videogameexpansion', 'videogamefranchise', 'videogamegenre', 'videogamemode', 'videogameplatform', 'videogamepublisher', 'videogameseries', 'videogametheme']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekLinksStreamParams = TypedDict('BoardgamegeekLinksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'objecttype': Required[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'objectid': Required[int],
    'linktype': Required[Literal['boardgame', 'boardgameaccessory', 'boardgameaccessoryartist', 'boardgameaccessorydesigner', 'boardgameartist', 'boardgamecategory', 'boardgamedesigner', 'boardgamedeveloper', 'boardgameeditor', 'boardgameexpansion', 'boardgamefamily', 'boardgamegraphicdesigner', 'boardgamehonor', 'boardgameinsertdesigner', 'boardgameintegration', 'boardgameissue', 'boardgameissueartist', 'boardgameissueauthor', 'boardgamemechanic', 'boardgamepublisher', 'boardgamesculptor', 'boardgamesolodesigner', 'boardgamesubdomain', 'boardgameversion', 'boardgameversionartist', 'boardgamewriter', 'cardset', 'containedin', 'contains', 'expandsboardgame', 'expandsvideogame', 'languages', 'reimplementation', 'reimplements', 'rpgartist', 'rpgdesigner', 'rpghonor', 'rpgissuearticleauthor', 'rpgissueartist', 'rpgissuedesigner', 'rpgissueproducer', 'rpgproducer', 'videogamebg', 'videogamedeveloper', 'videogameexpansion', 'videogamefranchise', 'videogamegenre', 'videogamemode', 'videogameplatform', 'videogamepublisher', 'videogameseries', 'videogametheme']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekMediaDefaultParams = TypedDict('BoardgamegeekMediaDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'type': NotRequired[Literal['image', 'video', 'file']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
    'sort': NotRequired[Literal['hot', 'recent']],
    'interval': NotRequired[Literal['alltime', 'today', 'twodays', 'last7', 'last30', 'year']],
    'gallery': NotRequired[Literal['all', 'game', 'person', 'creative', 'review', 'session', 'instructional', 'interview', 'unboxing', 'humor', 'other']],
    'tag': NotRequired[Literal['BoxFront', 'BoxBack', 'Components', 'Customized', 'Play', 'Miscellaneous', 'uncat']],
    'license': NotRequired[Literal['reuse', 'commercial', 'modify']],
    'languageid': NotRequired[str],
}, total=False)

BoardgamegeekMediaTextResponseParams = TypedDict('BoardgamegeekMediaTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'type': NotRequired[Literal['image', 'video', 'file']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
    'sort': NotRequired[Literal['hot', 'recent']],
    'interval': NotRequired[Literal['alltime', 'today', 'twodays', 'last7', 'last30', 'year']],
    'gallery': NotRequired[Literal['all', 'game', 'person', 'creative', 'review', 'session', 'instructional', 'interview', 'unboxing', 'humor', 'other']],
    'tag': NotRequired[Literal['BoxFront', 'BoxBack', 'Components', 'Customized', 'Play', 'Miscellaneous', 'uncat']],
    'license': NotRequired[Literal['reuse', 'commercial', 'modify']],
    'languageid': NotRequired[str],
}, total=False)

BoardgamegeekMediaStreamParams = TypedDict('BoardgamegeekMediaStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'type': NotRequired[Literal['image', 'video', 'file']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
    'sort': NotRequired[Literal['hot', 'recent']],
    'interval': NotRequired[Literal['alltime', 'today', 'twodays', 'last7', 'last30', 'year']],
    'gallery': NotRequired[Literal['all', 'game', 'person', 'creative', 'review', 'session', 'instructional', 'interview', 'unboxing', 'humor', 'other']],
    'tag': NotRequired[Literal['BoxFront', 'BoxBack', 'Components', 'Customized', 'Play', 'Miscellaneous', 'uncat']],
    'license': NotRequired[Literal['reuse', 'commercial', 'modify']],
    'languageid': NotRequired[str],
}, total=False)

BoardgamegeekRecommendationsDefaultParams = TypedDict('BoardgamegeekRecommendationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'showcount': NotRequired[int],
}, total=False)

BoardgamegeekRecommendationsTextResponseParams = TypedDict('BoardgamegeekRecommendationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'showcount': NotRequired[int],
}, total=False)

BoardgamegeekRecommendationsStreamParams = TypedDict('BoardgamegeekRecommendationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'showcount': NotRequired[int],
}, total=False)

BoardgamegeekReviewsDefaultParams = TypedDict('BoardgamegeekReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'id': Required[str],
}, total=False)

BoardgamegeekReviewsTextResponseParams = TypedDict('BoardgamegeekReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'id': Required[str],
}, total=False)

BoardgamegeekReviewsStreamParams = TypedDict('BoardgamegeekReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'id': Required[str],
}, total=False)

BoardgamegeekTaxonomyDefaultParams = TypedDict('BoardgamegeekTaxonomyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

BoardgamegeekTaxonomyTextResponseParams = TypedDict('BoardgamegeekTaxonomyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

BoardgamegeekTaxonomyStreamParams = TypedDict('BoardgamegeekTaxonomyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

BoardgamegeekThreadDefaultParams = TypedDict('BoardgamegeekThreadDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekThreadTextResponseParams = TypedDict('BoardgamegeekThreadTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekThreadStreamParams = TypedDict('BoardgamegeekThreadStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekThreadsDefaultParams = TypedDict('BoardgamegeekThreadsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'objecttype': NotRequired[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'objectid': Required[int],
    'forumid': NotRequired[int],
    'sort': NotRequired[Literal['hot', 'recent', 'active']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekThreadsTextResponseParams = TypedDict('BoardgamegeekThreadsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'objecttype': NotRequired[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'objectid': Required[int],
    'forumid': NotRequired[int],
    'sort': NotRequired[Literal['hot', 'recent', 'active']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekThreadsStreamParams = TypedDict('BoardgamegeekThreadsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'objecttype': NotRequired[Literal['thing', 'family', 'person', 'company', 'property', 'version']],
    'objectid': Required[int],
    'forumid': NotRequired[int],
    'sort': NotRequired[Literal['hot', 'recent', 'active']],
    'showcount': NotRequired[int],
    'pageid': NotRequired[int],
}, total=False)

BoardgamegeekUserDefaultParams = TypedDict('BoardgamegeekUserDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

BoardgamegeekUserTextResponseParams = TypedDict('BoardgamegeekUserTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

BoardgamegeekUserStreamParams = TypedDict('BoardgamegeekUserStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

BoardgamegeekUsersDefaultParams = TypedDict('BoardgamegeekUsersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

BoardgamegeekUsersTextResponseParams = TypedDict('BoardgamegeekUsersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

BoardgamegeekUsersStreamParams = TypedDict('BoardgamegeekUsersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)
