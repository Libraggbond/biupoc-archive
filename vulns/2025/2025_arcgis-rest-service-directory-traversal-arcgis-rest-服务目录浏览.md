---
title: 'arcgis-rest-service-directory-traversal: Arcgis REST 服务目录浏览'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ArcGIS REST
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/arcgis-rest-service-directory-traversal.yaml
biupoc_url: https://poc.biu.life/ti/hUaVUOvQWpz58ZZEjwDoqmq5fctGk7nzHHq2HT11nx3M4Nm01NHQHubEmEf8zcE3ErirJwijP1c4qZvIZZpIYd3IHOf65cElLWZAkXTrfoQVoVUQ9fI5M1C1K9nQ
references:
- https://cloud.tencent.com/developer/article/2149231
- https://comate.baidu.com/zh/page/wzpg2eyik8h
- https://blog.csdn.net/qq_34981755/article/details/160446655
- https://github.com/SleepingBag945/dddd/releases
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://enterprise.arcgis.com/zh-cn/server/10.7/administer/linux/about-server-directories.htm
- https://support.esri.com/zh-cn/knowledge-base/problem-unable-to-access-arcgis-rest-services-directory-000026829
- https://www.secevery.com/toBugInfo?id=1862072664820858881
---

# arcgis-rest-service-directory-traversal: Arcgis REST 服务目录浏览

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hUaVUOvQWpz58ZZEjwDoqmq5fctGk7nzHHq2HT11nx3M4Nm01NHQHubEmEf8zcE3ErirJwijP1c4qZvIZZpIYd3IHOf65cElLWZAkXTrfoQVoVUQ9fI5M1C1K9nQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ArcGIS REST
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ArcGIS REST 服务目录为系统中所有的 ArcGIS Server Web 服务以及可通过 REST 执行的操作提供了一种基于 HTML 的可浏览的表现方式。ArcGIS REST 服务目录会暴露系统发布的服务，通过点Web界面上的链接可以获取到系统服务敏感数据。当不希望用户浏览系统中的服务列表、在 Web 搜索中查找系统中的服务或通过 HTML 表单请求系统中的服务时，建议在生产系统中禁用服务目录功能。fofa: title="ArcGIS"

## PoC

```yaml
id: arcgis-rest-service-directory-traversal

info:
  name: Arcgis REST 服务目录浏览
  author: zan8in
  severity: medium
  verified: true
  description: |
    ArcGIS REST 服务目录为系统中所有的 ArcGIS Server Web 服务以及可通过 REST 执行的操作提供了一种基于 HTML 的可浏览的表现方式。ArcGIS REST 服务目录会暴露系统发布的服务，通过点Web界面上的链接可以获取到系统服务敏感数据。当不希望用户浏览系统中的服务列表、在 Web 搜索中查找系统中的服务或通过 HTML 表单请求系统中的服务时，建议在生产系统中禁用服务目录功能。
    fofa: title="ArcGIS"
  reference:
    - https://cloud.tencent.com/developer/article/2149231
  tags: arcgis,directorytraversal
  created: 2023/07/26

rules:
  r0:
    request:
      method: GET
      path: /arcgis/rest/services
    expression: |
      response.status == 200 && response.body.bcontains(b"Folder: /") && response.body.bcontains(b"ArcGIS REST Services Directory")
expression: r0()
```

独立文件：[`pocs/2025/2025_arcgis-rest-service-directory-traversal-arcgis-rest-服务目录浏览.yaml`](../../pocs/2025/2025_arcgis-rest-service-directory-traversal-arcgis-rest-服务目录浏览.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/arcgis-rest-service-directory-traversal.yaml
- https://cloud.tencent.com/developer/article/2149231
- https://comate.baidu.com/zh/page/wzpg2eyik8h
- https://blog.csdn.net/qq_34981755/article/details/160446655
- https://github.com/SleepingBag945/dddd/releases
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://enterprise.arcgis.com/zh-cn/server/10.7/administer/linux/about-server-directories.htm
- https://support.esri.com/zh-cn/knowledge-base/problem-unable-to-access-arcgis-rest-services-directory-000026829
- https://www.secevery.com/toBugInfo?id=1862072664820858881
