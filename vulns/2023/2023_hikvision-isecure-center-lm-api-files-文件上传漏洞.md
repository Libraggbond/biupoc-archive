---
title: HIKVISION iSecure Center /lm/api/files 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 海康威视
product: HIKVISION iSecure Center
published: '2023-11-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zB-uyqWfi2nw51jah-qLs6Gdx2MOjgxAapyUPQlKanmZn0AZxmR_QtQ6X0rta1c4m29M9sthQsa5rsJIZcg86Wbso0vd3Yqb_MMqQ8wZZf7wLfis
references:
- https://gobysec.net/updates#HIKVISION
---

# HIKVISION iSecure Center /lm/api/files 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zB-uyqWfi2nw51jah-qLs6Gdx2MOjgxAapyUPQlKanmZn0AZxmR_QtQ6X0rta1c4m29M9sthQsa5rsJIZcg86Wbso0vd3Yqb_MMqQ8wZZf7wLfis) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：HIKVISION iSecure Center
- **收录日期**：2023-11-17
- **PoC 状态**：Not yet public

## 描述

HiKVISION 综合安防管理平台 iSecure Center 提供了视频、一卡通、停车场、人脸应用、事件服务、报警检测、测温应用等方面的能力开放。HiKVISION 综合安防管理平台存在任意文件上传漏洞，攻击者可通过该漏洞在服务器端上传任意文件，执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#HIKVISION
