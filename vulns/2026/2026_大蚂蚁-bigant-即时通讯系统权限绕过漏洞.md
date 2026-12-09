---
title: 大蚂蚁 (BigAnt) 即时通讯系统权限绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: ''
product: 大蚂蚁BigAnt即时通讯系统
published: '2026-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WXBhAchD74Q7MDVH1C_coUdxmVAI43WnHlR-CwzTz_1SR4EplXraMHmj8wEyX0ipUpAN_Qgnp9fEwPmfZ7esor9CM9X470uAbsheZzyxoW69eA
references:
- https://mrxn.net/jswz/bigant-loginByToken-authbypass.html
- https://mrxn.net/tag/%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87
- https://www.gsdzj.gov.cn/info/1033/12199.htm
- https://avd.aliyun.com/detail?id=AVD-2012-6274
- https://vulncheck.com/blog/bigant-cve-2025-0364
- https://gbhackers.com/bigant-server-vulnerability/
- https://www.kb.cert.org/vuls/id/990652
- https://cn-sec.com/archives/3922830.html
---

# 大蚂蚁 (BigAnt) 即时通讯系统权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WXBhAchD74Q7MDVH1C_coUdxmVAI43WnHlR-CwzTz_1SR4EplXraMHmj8wEyX0ipUpAN_Qgnp9fEwPmfZ7esor9CM9X470uAbsheZzyxoW69eA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：大蚂蚁BigAnt即时通讯系统
- **收录日期**：2026-02-09
- **PoC 状态**：Not yet public

## 描述

BigAnt的 loginByToken 接口存在逻辑错误，可导致权限绕过以任意用户身份登录进系统，从而造成系统敏感信息泄露，甚至系统权限丢失。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/bigant-loginByToken-authbypass.html
- https://mrxn.net/tag/%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87
- https://www.gsdzj.gov.cn/info/1033/12199.htm
- https://avd.aliyun.com/detail?id=AVD-2012-6274
- https://vulncheck.com/blog/bigant-cve-2025-0364
- https://gbhackers.com/bigant-server-vulnerability/
- https://www.kb.cert.org/vuls/id/990652
- https://cn-sec.com/archives/3922830.html
