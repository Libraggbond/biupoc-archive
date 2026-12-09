---
title: 汉王e脸通 queryPersonnel.do 敏感信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: 汉王
product: 汉王e脸通
published: '2025-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BRZl79ALmmiOc4YpBoq3V2sV8W7Dfv8ZO5gzuf1lrmXo7-pM0F0polLtlRjNXrrUxP5RTYGpS6OChycSMZgOnyhKgfFTWugE0lM7dCNSzfSnpxk
references:
- https://mrxn.net/jswz/hanvon-efacego-wxLogin-auth-bypass-data-leak.html
- https://blog.csdn.net/murphysec/article/details/149058449
- https://mrxn.net/jswz/hanvon-efacego-queryMeetingFile-sqli.html
- https://mrxn.net/jswz/hanvon-efacego-queryAlarmEvent-sqli.html
- https://mrxn.net/jswz/hanvon-efacego-getEmployeeByTeamId-sqli.html
- https://mrxn.net/jswz/hanvon-efacego-getAllRecord-sqli.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/bigblackhat/oFx/blob/main/docs/CHANGELOG.md
---

# 汉王e脸通 queryPersonnel.do 敏感信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BRZl79ALmmiOc4YpBoq3V2sV8W7Dfv8ZO5gzuf1lrmXo7-pM0F0polLtlRjNXrrUxP5RTYGpS6OChycSMZgOnyhKgfFTWugE0lM7dCNSzfSnpxk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：汉王e脸通
- **收录日期**：2025-06-05
- **PoC 状态**：Not yet public

## 描述

敏感信息泄露漏洞是指由于系统或应用程序的安全措施不足，导致敏感信息（如用户数据、系统配置、内部通信等）被未授权的第三方获取。这种漏洞可能由于不当的配置、缺乏访问控制、不安全的数据处理和传输等原因造成。攻击者可能利用泄露的信息进行进一步的攻击，如身份盗窃、欺诈、数据篡改等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-wxLogin-auth-bypass-data-leak.html
- https://blog.csdn.net/murphysec/article/details/149058449
- https://mrxn.net/jswz/hanvon-efacego-queryMeetingFile-sqli.html
- https://mrxn.net/jswz/hanvon-efacego-queryAlarmEvent-sqli.html
- https://mrxn.net/jswz/hanvon-efacego-getEmployeeByTeamId-sqli.html
- https://mrxn.net/jswz/hanvon-efacego-getAllRecord-sqli.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/bigblackhat/oFx/blob/main/docs/CHANGELOG.md
