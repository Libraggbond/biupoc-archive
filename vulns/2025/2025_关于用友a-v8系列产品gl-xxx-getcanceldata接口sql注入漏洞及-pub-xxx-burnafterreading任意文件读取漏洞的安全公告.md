---
title: 关于用友A++V8系列产品gl/XXX/getCancelData接口SQL注入漏洞及/pub/XXX/burnAfterReading任意文件读取漏洞的安全公告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: 用友A++ V8 系列
published: '2025-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lPotjXa5gNBz7hMChshpNVxkJVo8Ooi-GVSPzrhw0vw4A2GdSzSf9wYtDh-zLt-2hLg6G4lxtM5AC8jaDPaOBwZG1NDExRKjgkmZYgqZ1VR01BTwxAQFjQgdpmcXpEI61D_jhdJabtAvSn8RmOM2Qk-kKVjhMCNNE0a5O01PULcMnKwSzOFWejI2TlyY5QIU9fCrbYZ0sgrzCLXGrC4Sqg
references:
- https://www.ufida168.com/case_detail/4369.html
- https://www.ufida168.com/News/p-3008-8.html
- https://www.ufida168.com/support/1581825324334424064-2950-10.html
---

# 关于用友A++V8系列产品gl/XXX/getCancelData接口SQL注入漏洞及/pub/XXX/burnAfterReading任意文件读取漏洞的安全公告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lPotjXa5gNBz7hMChshpNVxkJVo8Ooi-GVSPzrhw0vw4A2GdSzSf9wYtDh-zLt-2hLg6G4lxtM5AC8jaDPaOBwZG1NDExRKjgkmZYgqZ1VR01BTwxAQFjQgdpmcXpEI61D_jhdJabtAvSn8RmOM2Qk-kKVjhMCNNE0a5O01PULcMnKwSzOFWejI2TlyY5QIU9fCrbYZ0sgrzCLXGrC4Sqg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：用友A++ V8 系列
- **收录日期**：2025-07-11
- **PoC 状态**：Not yet public

## 描述

<span style="color: rgb(96, 98, 102);">用友政务公司获知财务云V8</span><span style="color: rgb(96, 98, 102); background-color: rgb(245, 247, 250);">系/gl/XXX/getCancelData接口存在sql注入漏洞</span>及/pub/XXX/burnAfterReading任意文件读取漏洞<span style="color: rgb(96, 98, 102); background-color: rgb(245, 247, 250);">，攻击者通过弱口令获取合法用户的cookie信息，然后构造恶意请求，导致敏感数据泄漏。团队第一时间组织人员进行响应,对此次系统存在的漏洞进行分析及处理，并发布相关解决补丁，对相关支持人员进行培训;现针对上述漏洞进行完善修复。各版本需根据对应的补丁更新最新的安全漏洞补丁解决上述漏洞。</span>

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/case_detail/4369.html
- https://www.ufida168.com/News/p-3008-8.html
- https://www.ufida168.com/support/1581825324334424064-2950-10.html
