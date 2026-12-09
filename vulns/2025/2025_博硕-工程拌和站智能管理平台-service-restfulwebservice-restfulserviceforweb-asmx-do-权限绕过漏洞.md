---
title: 博硕 工程拌和站智能管理平台 /Service/RESTFulWebService/RESTFulServiceForWeb.asmx/Do 权限绕过漏洞
cve: ''
severity: 严重
type: 权限绕过,HW-2023
vendor: ''
product: 博硕 工程拌和站智能管理平台
published: '2025-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/k91KF_nukLiS3B6Cean2QlbQkC4FSTY3Czb0nICO8kPyDPalIAiy9B-e5QiYHt-69ReiIrnIhi9gkiO_0YCGQhSLKHfgpt-dYKj-OHRgrrxYdmeb1tOj3_r08roGK-acioTqEiJt5oed2C6rIYzFTUaLVLn5hkXX2UcdECk
references:
- https://www.bosure.cn/show-396.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-57343
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
---

# 博硕 工程拌和站智能管理平台 /Service/RESTFulWebService/RESTFulServiceForWeb.asmx/Do 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k91KF_nukLiS3B6Cean2QlbQkC4FSTY3Czb0nICO8kPyDPalIAiy9B-e5QiYHt-69ReiIrnIhi9gkiO_0YCGQhSLKHfgpt-dYKj-OHRgrrxYdmeb1tOj3_r08roGK-acioTqEiJt5oed2C6rIYzFTUaLVLn5hkXX2UcdECk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：权限绕过,HW-2023
- **影响产品**：博硕 工程拌和站智能管理平台
- **收录日期**：2025-11-07
- **PoC 状态**：Not yet public

## 描述

&nbsp;山东博硕自动化技术有限公司 工程拌和站智能管理平台具有项目部浇筑令下发到拌和站及施工队、施工队手机APP申请派车、实验室配比管理、生产派车智能调度、远程集中控制、生产线自动接收任务、车辆排队及运输过程监控、混凝土电子签收、生产进度统计等功能，实现了工程拌和站生产业务的信息化、规范化、智能化，既做到了混凝土生产全过程的闭环精细化控制，又提高了效率，减少了人员参与，降低了工作量。博硕工程拌和站智能管理平台凭证伪造漏洞，该系统鉴权时读取http请求头AppState0的内容，该内容是一个固定的值。存在凭证伪造。攻击者通过该漏洞以管理员权限进入网站后台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.bosure.cn/show-396.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-57343
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
