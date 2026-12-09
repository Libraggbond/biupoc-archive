---
title: 时空智友企业流程化管控系统 /formservice updater.uploadStudioFile XXE漏洞
cve: ''
severity: 中危
type: XXE
vendor: 时空智友
product: 时空智友
published: '2024-12-25 11:30:38'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ausdDTP5PsFdo7KA8_NKw6ueqq2Az2TSyrXRi5QZfmTGppIJfGxD57gEIZS1gepkemNKD7zWrPSSxym1YSfk6EuC-mGe2Khi_jfBSBUOzyDWVxV0vm9mmoA27QoN7Z07n5rk-SYtJXUM6U5TotEFdHWX
references:
- https://mrxn.net/jswz/yonyou-updater-startUpdateStudio-xxe.html
- https://cn-sec.com/archives/4879673.html
- https://cn-sec.com/archives/tag/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B
- https://cn-sec.com/archives/tag/formservice
- https://mrxn.net/jswz/yonyou-updater-getStudioFile-fileread.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%91%E6%97%B6%E7%A9%BA/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8BERP%E7%B3%BB%E7%BB%9Fupdater.uploadStudioFile%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cve.imfht.com/detail/CVE-2025-11140?lang=en
---

# 时空智友企业流程化管控系统 /formservice updater.uploadStudioFile XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ausdDTP5PsFdo7KA8_NKw6ueqq2Az2TSyrXRi5QZfmTGppIJfGxD57gEIZS1gepkemNKD7zWrPSSxym1YSfk6EuC-mGe2Khi_jfBSBUOzyDWVxV0vm9mmoA27QoN7Z07n5rk-SYtJXUM6U5TotEFdHWX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：时空智友
- **收录日期**：2024-12-25 11:30:38
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-updater-startUpdateStudio-xxe.html
- https://cn-sec.com/archives/4879673.html
- https://cn-sec.com/archives/tag/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8B
- https://cn-sec.com/archives/tag/formservice
- https://mrxn.net/jswz/yonyou-updater-getStudioFile-fileread.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%91%E6%97%B6%E7%A9%BA/%E6%97%B6%E7%A9%BA%E6%99%BA%E5%8F%8BERP%E7%B3%BB%E7%BB%9Fupdater.uploadStudioFile%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cve.imfht.com/detail/CVE-2025-11140?lang=en
