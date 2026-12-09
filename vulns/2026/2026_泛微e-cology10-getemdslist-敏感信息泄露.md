---
title: 泛微E-cology10 getEmDsList 敏感信息泄露
cve: ''
severity: 高危
type: 信息泄漏
vendor: 泛微
product: 泛微E-cology10
published: '2026-03-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XaQKLixJ1wMaQkCFPOeQ3BtR14M00RipbbD6n_4iVFgljS2R_-jdRbRxWanRAgDlEPD5IdeNMVHw-wttlWpWNTPIGE-ATg2a8fI
references:
- https://cn-sec.com/archives/5131693.html
- https://zone.ci/secarticles/wx/514497.html
- https://cn-sec.com/archives/tag/e-cology
- https://github.com/chainreactors/picker/issues/1189
- https://security.zone.ci/e/tags/?tagname=%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2
---

# 泛微E-cology10 getEmDsList 敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XaQKLixJ1wMaQkCFPOeQ3BtR14M00RipbbD6n_4iVFgljS2R_-jdRbRxWanRAgDlEPD5IdeNMVHw-wttlWpWNTPIGE-ATg2a8fI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：泛微E-cology10
- **收录日期**：2026-03-20
- **PoC 状态**：Not yet public

## 描述

泛微Ecology10 getEmDsList接口在未进行任何身份验证或授权检查的情况下，向请求方返回了系统内部多个数据源（DataSource）的配置信息。这些信息包含了数据库的连接地址（url）、用户名（username）、加密后或明文的密码（password）等核心敏感凭证。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/5131693.html
- https://zone.ci/secarticles/wx/514497.html
- https://cn-sec.com/archives/tag/e-cology
- https://github.com/chainreactors/picker/issues/1189
- https://security.zone.ci/e/tags/?tagname=%E6%95%8F%E6%84%9F%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2
