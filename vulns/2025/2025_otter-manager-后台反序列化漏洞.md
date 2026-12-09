---
title: Otter Manager 后台反序列化漏洞
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: ''
product: Otter Manager
published: '2025-05-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yEGK6IogcwOQxBhLei2pHE0nZQN8u4V2qkx1jYU9p9GA18iA7XYUb9k-BdhkYSUsjwq65T4jJbRrFajlWe8
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Alibaba-otter-manager%E5%88%86%E5%B8%83%E5%BC%8F%E6%95%B0%E6%8D%AE%E5%BA%93%E5%90%8C%E6%AD%A5%E7%B3%BB%E7%BB%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F-CNVD-2021-16592.md
- https://github.com/Threekiii/Awesome-POC
- https://gitee.com/d0ng1u/Vulnerability
- https://github.com/0day404/vulnerability-poc
- https://github.com/J1ezds/Vulnerability-Wiki-page/blob/main/README.md
- https://zhi.oscs1024.com/7397.html
- https://avd.aliyun.com/product?prod=otter&page=-14
---

# Otter Manager 后台反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yEGK6IogcwOQxBhLei2pHE0nZQN8u4V2qkx1jYU9p9GA18iA7XYUb9k-BdhkYSUsjwq65T4jJbRrFajlWe8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：Otter Manager
- **收录日期**：2025-05-26
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Alibaba-otter-manager%E5%88%86%E5%B8%83%E5%BC%8F%E6%95%B0%E6%8D%AE%E5%BA%93%E5%90%8C%E6%AD%A5%E7%B3%BB%E7%BB%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F-CNVD-2021-16592.md
- https://github.com/Threekiii/Awesome-POC
- https://gitee.com/d0ng1u/Vulnerability
- https://github.com/0day404/vulnerability-poc
- https://github.com/J1ezds/Vulnerability-Wiki-page/blob/main/README.md
- https://zhi.oscs1024.com/7397.html
- https://avd.aliyun.com/product?prod=otter&page=-14
