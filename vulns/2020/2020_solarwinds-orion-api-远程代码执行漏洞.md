---
title: SolarWinds Orion API 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: solarwinds
product: SolarWinds Orion
published: '2020-12-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OYNWqHfz53QjbJKpmun9trtEhwGCU75ZeiXfzyNlfBtaDwUZ-kovIgf58CdznmwuQDuS3N4JbgtXuCH39NayoO1Y55ia6lKF
references:
- https://github.com/B1anda0/CVE-2020-10148
- https://github.com/tzwlhack/Vulnerability/blob/main/CVE-2020-10148%20SolarWinds%20Orion%20API%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://it.ruc.edu.cn/wlaq/3ce71f883e8f4b66b629785bcee726bf.htm
- https://stack.chaitin.com/vuldb/detail/fae1f7c5-8b7b-438f-a807-2b4889dcbbe5
- https://www.venustech.com.cn/new_type/aqtg/20201228/22237.html
- https://zhuanlan.zhihu.com/p/343803207
- https://blog.csdn.net/weixin_44146996/article/details/112022317
- https://cloud.tencent.com/developer/article/1766530
- https://nvd.nist.gov/vuln/detail/CVE-2020-10148
- https://kb.cert.org/vuls/id/843464
- https://www.solarwinds.com/securityadvisory
---

# SolarWinds Orion API 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OYNWqHfz53QjbJKpmun9trtEhwGCU75ZeiXfzyNlfBtaDwUZ-kovIgf58CdznmwuQDuS3N4JbgtXuCH39NayoO1Y55ia6lKF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：SolarWinds Orion
- **收录日期**：2020-12-30
- **PoC 状态**：Not yet public

## 描述

SolarWinds Inc. 是一家美国公司，为企业提软件以帮助管理其网络，系统和信息技术基础架构。攻击者通过构造恶意URI，可以绕过API身份验证，从而利用API功能造成远程代码执行漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/B1anda0/CVE-2020-10148
- https://github.com/tzwlhack/Vulnerability/blob/main/CVE-2020-10148%20SolarWinds%20Orion%20API%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://it.ruc.edu.cn/wlaq/3ce71f883e8f4b66b629785bcee726bf.htm
- https://stack.chaitin.com/vuldb/detail/fae1f7c5-8b7b-438f-a807-2b4889dcbbe5
- https://www.venustech.com.cn/new_type/aqtg/20201228/22237.html
- https://zhuanlan.zhihu.com/p/343803207
- https://blog.csdn.net/weixin_44146996/article/details/112022317
- https://cloud.tencent.com/developer/article/1766530
- https://nvd.nist.gov/vuln/detail/CVE-2020-10148
- https://kb.cert.org/vuls/id/843464
- https://www.solarwinds.com/securityadvisory
