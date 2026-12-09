---
title: 汉王e脸通综合管理平台 /manage/antisubmarine/queryAntisubmarineList.do SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2025
vendor: 汉王
product: ''
published: '2026-10-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TE7F-Ua10x5lia0PiL66A7NaI_jmbmNWF1KlMy56Md87u9h1_8VFDFnkw9d1aAW82uPOv7HLjxF_26MRsGslDZgG7YZ7FXBewHr3vcztg-gNY6OkHuWMdEj1lqnObnVHvaTVAWO5APOQLPqgJqYeJx_0
references:
- https://gobysec.net/updates#
---

# 汉王e脸通综合管理平台 /manage/antisubmarine/queryAntisubmarineList.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TE7F-Ua10x5lia0PiL66A7NaI_jmbmNWF1KlMy56Md87u9h1_8VFDFnkw9d1aAW82uPOv7HLjxF_26MRsGslDZgG7YZ7FXBewHr3vcztg-gNY6OkHuWMdEj1lqnObnVHvaTVAWO5APOQLPqgJqYeJx_0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2025
- **收录日期**：2026-10-26
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台是汉王科技面向智慧园区、智慧社区场景推出的人脸识别门禁与综合管理平台，涵盖人员管理、门禁通行、考勤、访客、会议签到、防尾随（antisubmarine）等核心业务模块，广泛应用于政府、企业园区等场景。该平台 /manage/antisubmarine/queryAntisubmarineList.do 接口存在SQL注入漏洞，攻击者可获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
