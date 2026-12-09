---
title: 中科汇联AiSearch系统存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 中科汇联AiSearch系统
published: '2025-07-17 14:29:11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VsRgy8d3kRiXaYdYEE-W5J5JHswUz14JBKuwY4T3mzi-Q-PPLx5qNdkLfHlIKKGEbtZBSfK8r9blxbfYz5-dhl69qa04tFMHvczfBFjUIwh_Sys
references:
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://avd.aliyun.com/detail?id=AVD-2021-898722
- https://www.secevery.com/toBugInfo?id=1858788534473506817
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0132747
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2011-03502
- https://cn-sec.com/archives/4276873.html
---

# 中科汇联AiSearch系统存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VsRgy8d3kRiXaYdYEE-W5J5JHswUz14JBKuwY4T3mzi-Q-PPLx5qNdkLfHlIKKGEbtZBSfK8r9blxbfYz5-dhl69qa04tFMHvczfBFjUIwh_Sys) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：中科汇联AiSearch系统
- **收录日期**：2025-07-17 14:29:11
- **PoC 状态**：Not yet public

## 描述

中科汇联AiSearch系统存在任意文件上传漏洞，由于未对用户的输入进行严格的校验和过滤，未经身份验证的攻击者可通过构造特定的URL绕过认证上传恶意文件，从而控制目标服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://avd.aliyun.com/detail?id=AVD-2021-898722
- https://www.secevery.com/toBugInfo?id=1858788534473506817
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0132747
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2011-03502
- https://cn-sec.com/archives/4276873.html
