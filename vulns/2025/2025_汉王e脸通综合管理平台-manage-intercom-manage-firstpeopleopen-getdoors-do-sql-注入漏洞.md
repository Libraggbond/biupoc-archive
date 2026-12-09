---
title: 汉王e脸通综合管理平台 /manage/intercom/..;/..;/manage/firstPeopleOpen/getDoors.do SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,HW-2025,AI
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hHblpv4V4c_ouyD043gb5mDaF3W4zSZ8gaicRKeR8Nw_qbUKbRJUN3bxjIRgeoVhGArOuZNTDaK-WuHOQH8pa_sU2WY9Tl3PhA8qfLGpPjXb7WGd8KbTpnA31B-DEtgQdBuwO3i5BmXExM9AkzwotR8X-DJSyNsdZkDxUmaekg
references:
- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
- https://www.wlaqsys.com/page/4
- https://mrxn.net/author/1/page/17
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/jswz/hanvon-efacego-getDoors-sqli.html
---

# 汉王e脸通综合管理平台 /manage/intercom/..;/..;/manage/firstPeopleOpen/getDoors.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hHblpv4V4c_ouyD043gb5mDaF3W4zSZ8gaicRKeR8Nw_qbUKbRJUN3bxjIRgeoVhGArOuZNTDaK-WuHOQH8pa_sU2WY9Tl3PhA8qfLGpPjXb7WGd8KbTpnA31B-DEtgQdBuwO3i5BmXExM9AkzwotR8X-DJSyNsdZkDxUmaekg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,HW-2025,AI
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-02
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台是一款用于智慧园区管理的综合性平台，提供门禁管理、人员管理等功能。该平台的 /manage/firstPeopleOpen/getDoors.do 接口存在SQL注入漏洞，攻击者可以通过构造恶意SQL语句注入参数order，导致数据库信息泄露或进一步利用。该漏洞可能影响使用该平台的门禁管理系统，尤其是部署在关键场景中的系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
- https://www.wlaqsys.com/page/4
- https://mrxn.net/author/1/page/17
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/jswz/hanvon-efacego-getDoors-sqli.html
