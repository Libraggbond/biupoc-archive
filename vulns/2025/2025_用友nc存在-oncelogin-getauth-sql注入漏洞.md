---
title: 用友NC存在 oncelogin/getAuth SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2025-11-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GkZ9mM_fQ7b2SDR4o_WtjsjQflcjLqAj63KqISi9qhN9fpp1FqoXlV7u_LOGrNBrDZYTuPlrG9NbRQm3RMJCd-M9QLCzxgQTo8N3
references:
- https://mrxn.net/jswz/yonyou-nc-oncelogin-getAuth-sqli.html
- https://ddpoc.com/DVB-2025-10397.html
- https://www.ufida168.com/case_detail/4634.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-process%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 用友NC存在 oncelogin/getAuth SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GkZ9mM_fQ7b2SDR4o_WtjsjQflcjLqAj63KqISi9qhN9fpp1FqoXlV7u_LOGrNBrDZYTuPlrG9NbRQm3RMJCd-M9QLCzxgQTo8N3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2025-11-27
- **PoC 状态**：Not yet public

## 描述

用友NC /portal/pt/oncelogin/getAuth 接口处存在SQL注入漏洞，攻击者可构造恶意请求获取敏感信息内容。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-oncelogin-getAuth-sqli.html
- https://ddpoc.com/DVB-2025-10397.html
- https://www.ufida168.com/case_detail/4634.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-process%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
