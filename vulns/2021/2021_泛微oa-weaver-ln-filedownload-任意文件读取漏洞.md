---
title: 泛微OA /weaver/ln.FileDownload 任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: 泛微
product: 泛微OA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EzFSxGh4BpY8osAH42G66-Aa8O8S-fmgU_SFMVPzHtA08tBP6VqaaSibqwvUxIjPcd28hjnztSF9QX9QUPL4F0dIOf_XYmoAad_sEeMgbDttbaOr
references:
- https://www.ddpoc.com/DVB-2021-2253.html
---

# 泛微OA /weaver/ln.FileDownload 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EzFSxGh4BpY8osAH42G66-Aa8O8S-fmgU_SFMVPzHtA08tBP6VqaaSibqwvUxIjPcd28hjnztSF9QX9QUPL4F0dIOf_XYmoAad_sEeMgbDttbaOr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：泛微OA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】泛微-协同商务系统 【涉及版本】泛微-协同商务系统(ecology8)【漏洞描述】泛微OA办公系统是一个能向企业提供一个协同的、集成的办公环境,使所有的办公人员都在统一且个性化的信息门户中一起工作,摆脱时间和地域的限制,实现协同工作与知识管理的系统。由于配置不当，造成了在ln.FileDownload处可以进行任意license文件的下载和读取，从而泄露了大量的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2253.html
