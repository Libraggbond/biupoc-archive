---
title: 广联达-Linkworks 协同办公管理平台 /Org/service/Service.asmx/GetUserByUserCode SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 广联达
product: 广联达Linkworks
published: '2025-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/adaI7IENjsaLInR4IgQ5kpDhlM8_uu6CxddctXSH9wvC6hG-NCVdQXfm3wB53_ucJexduXlfdC4mtThMioM5sTV6okHq3L-zporzvBCQebeXWstazxz_P8puwg2CeDN35jZGyjMm3owqalriAP_6PJNu09HiIoGGWogSW5k
references:
- https://lmboke.com/archives/guang-lian-da-linkworks-getuserbyusercode-sql-zhu-ru-lou-dong
- https://github.com/OracleNep/GlodonScan/blob/main/EXP.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BE-linkworks-gwgdwebservice%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/OracleNep/GlodonScan
- https://blog.csdn.net/qq_36618918/article/details/135915705
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-58350
---

# 广联达-Linkworks 协同办公管理平台 /Org/service/Service.asmx/GetUserByUserCode SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/adaI7IENjsaLInR4IgQ5kpDhlM8_uu6CxddctXSH9wvC6hG-NCVdQXfm3wB53_ucJexduXlfdC4mtThMioM5sTV6okHq3L-zporzvBCQebeXWstazxz_P8puwg2CeDN35jZGyjMm3owqalriAP_6PJNu09HiIoGGWogSW5k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：广联达Linkworks
- **收录日期**：2025-02-08
- **PoC 状态**：Not yet public

## 描述

广联达-Linkworks协同办公管理平台是一款围绕工程项目全生命周期的管理系统，为客户提供数字化软硬件产品及解决方案。该平台的多个接口（如 GetUserByEmployeeCode、GetUserByUserCode、EmailAccountOrgUserService.asmx、DataExchange.ashx）存在SQL注入漏洞，未经身份认证的攻击者可通过这些接口获取用户名、密码等敏感信息，可能导致数据泄露和系统被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://lmboke.com/archives/guang-lian-da-linkworks-getuserbyusercode-sql-zhu-ru-lou-dong
- https://github.com/OracleNep/GlodonScan/blob/main/EXP.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BE-linkworks-gwgdwebservice%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/OracleNep/GlodonScan
- https://blog.csdn.net/qq_36618918/article/details/135915705
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-58350
