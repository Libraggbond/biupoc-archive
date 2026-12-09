---
title: QCData 品质数据管理专家存在敏感信息泄露
cve: ''
severity: 高危
type: 信息泄漏,认证绕过/未认证
vendor: ''
product: QCData
published: '2026-02-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1SfKXabCAXuk0PhVmN1jWG0qC2ZhxdMst7JY-G-4pAknRyjzw8RKgIf-TEYTMNNnqUH2o2OERWtJMunhJAKJv4e9KYFedxka7Rg0UhCWbqj74Q
references:
- https://ddpoc.com/DVB-2026-10883.html
- https://www.ddpoc.com/DVB-2026-10895.html
- https://ddpoc.com/DVB-2026-10899.html
- https://ddpoc.com/DVB-2026-10787.html
---

# QCData 品质数据管理专家存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1SfKXabCAXuk0PhVmN1jWG0qC2ZhxdMst7JY-G-4pAknRyjzw8RKgIf-TEYTMNNnqUH2o2OERWtJMunhJAKJv4e9KYFedxka7Rg0UhCWbqj74Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏,认证绕过/未认证
- **影响产品**：QCData
- **收录日期**：2026-02-27
- **PoC 状态**：Not yet public

## 描述

QCData 品质数据管理专家存在敏感信息泄露，泄露系统用户的账号密码，经过base64解密可得到明文密码，直接登录系统后台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2026-10883.html
- https://www.ddpoc.com/DVB-2026-10895.html
- https://ddpoc.com/DVB-2026-10899.html
- https://ddpoc.com/DVB-2026-10787.html
