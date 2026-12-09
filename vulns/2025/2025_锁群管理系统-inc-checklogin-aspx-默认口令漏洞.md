---
title: 锁群管理系统 /inc/CheckLogin.aspx 默认口令漏洞
cve: ''
severity: 中危
type: 默认口令,两高一弱2025
vendor: ''
product: 锁群管理系统
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZUjwwNvvfRpeDGdaWu86_AVjSr7c7qdWwJVenmIfXM7X9STPjdRgEi_6SU0rn95BmSKGpRtfhj2f7opwkYnJ2E7EbR6XBMBCRJudSHN7c8PrQhMvng
references:
- https://developer.aliyun.com/article/1159899
- https://github.com/Awrrays/Frame-DefaultPass
- https://tools.sbbbb.cn/defaultpasswd/
- https://github.com/adysec/POC
---

# 锁群管理系统 /inc/CheckLogin.aspx 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZUjwwNvvfRpeDGdaWu86_AVjSr7c7qdWwJVenmIfXM7X9STPjdRgEi_6SU0rn95BmSKGpRtfhj2f7opwkYnJ2E7EbR6XBMBCRJudSHN7c8PrQhMvng) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：默认口令,两高一弱2025
- **影响产品**：锁群管理系统
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

锁群管理系统存在默认口令漏洞，攻击者可以通过访问/inc/CheckLogin.aspx接口并使用默认的用户名和密码（如admin:123456）进行登录，进而获取系统权限，可能导致敏感信息泄露和系统被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://developer.aliyun.com/article/1159899
- https://github.com/Awrrays/Frame-DefaultPass
- https://tools.sbbbb.cn/defaultpasswd/
- https://github.com/adysec/POC
