---
title: 汉王EFaceGO /manage/systemLogMgr/queryManageDeviceLogs.do SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 汉王
product: 汉王EFaceGO
published: '2026-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Or5-Z7HuCJgqSUh_EnzveVe8_DQQEtN218WM1348S5PAqTT5admJqDZ5itcvk02_gSoTWRPoiZtYCo7CVZOgYgRrigTMlTZgzAueTf7nriFSZrzpHbx9b-26MUTZnC265g
references:
- https://ddpoc.com/DVB-2025-10214.html
- https://zone.ci/secarticles/wx/505603.html
- https://www.gm7.org/archives/47943
---

# 汉王EFaceGO /manage/systemLogMgr/queryManageDeviceLogs.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Or5-Z7HuCJgqSUh_EnzveVe8_DQQEtN218WM1348S5PAqTT5admJqDZ5itcvk02_gSoTWRPoiZtYCo7CVZOgYgRrigTMlTZgzAueTf7nriFSZrzpHbx9b-26MUTZnC265g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：汉王EFaceGO
- **收录日期**：2026-04-24
- **PoC 状态**：Not yet public

## 描述

汉王EFaceGO是汉王科技股份有限公司推出的一款智能人脸识别考勤管理系统，提供人脸识别、考勤管理、门禁控制、访客管理等核心功能，广泛应用于政府机关、企事业单位、学校、工厂等场景。该系统采用B/S架构，支持多级组织管理、数据统计分析、移动端应用等功能。汉王EFaceGO的 /manage/systemLogMgr/queryManageDeviceLogs.do 接口存在SQL注入漏洞，攻击者可通过order参数构造恶意SQL语句，利用UPDATEXML函数触发数据库错误，获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10214.html
- https://zone.ci/secarticles/wx/505603.html
- https://www.gm7.org/archives/47943
