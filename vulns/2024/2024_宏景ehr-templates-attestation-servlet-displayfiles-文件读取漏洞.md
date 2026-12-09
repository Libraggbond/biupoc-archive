---
title: 宏景eHR /templates/attestation/../../servlet/DisplayFiles 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 宏景
product: 宏景eHR
published: '2024-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vDlPocVg5VlgdTUZ-aif148X2EwW1yH-CrGsYqtvjUTs6eUANxDbx20D-_bNOOXvwa899kqnQp7pf78rKvuJASxNshIxTNMzBHOSoEFYSrrbHtMWPnWWEkT-gQUyucDOzep6
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AF%20DisplayFiles%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://www.cnblogs.com/pa0fu/p/18248137
- https://cn-sec.com/archives/2529749.html
- https://cn-sec.com/archives/2531655.html
- https://cn-sec.com/archives/3710227.html
- https://cn-sec.com/archives/2670843.html
- https://github.com/adminlove520/pocWiki/blob/main/%E5%AE%8F%E6%99%AFeHR-HCM-DisplayExcelCustomReport%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18214032
- https://cnvd.org.cn/flaw/show/CNVD-2022-91433
- https://www.lsgx.com.cn/info/tzgg_info/8905.html
---

# 宏景eHR /templates/attestation/../../servlet/DisplayFiles 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vDlPocVg5VlgdTUZ-aif148X2EwW1yH-CrGsYqtvjUTs6eUANxDbx20D-_bNOOXvwa899kqnQp7pf78rKvuJASxNshIxTNMzBHOSoEFYSrrbHtMWPnWWEkT-gQUyucDOzep6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：宏景eHR
- **收录日期**：2024-11-15
- **PoC 状态**：Not yet public

## 描述

宏景eHR DisplayFiles接口处存在任意文件读取漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件(如数据库配置文件、系统配置文件)、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AF%20DisplayFiles%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://www.cnblogs.com/pa0fu/p/18248137
- https://cn-sec.com/archives/2529749.html
- https://cn-sec.com/archives/2531655.html
- https://cn-sec.com/archives/3710227.html
- https://cn-sec.com/archives/2670843.html
- https://github.com/adminlove520/pocWiki/blob/main/%E5%AE%8F%E6%99%AFeHR-HCM-DisplayExcelCustomReport%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18214032
- https://cnvd.org.cn/flaw/show/CNVD-2022-91433
- https://www.lsgx.com.cn/info/tzgg_info/8905.html
