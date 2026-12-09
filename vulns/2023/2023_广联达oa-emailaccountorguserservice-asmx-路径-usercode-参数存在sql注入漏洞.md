---
title: 广联达OA /EmailAccountOrgUserService.asmx 路径 usercode 参数存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 广联达
product: 广联达OA
published: '2023-08-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yH4zavccVEx4DEsjvcia1555EodWHr_pVUb2-28TTm0RZA4ilqmCqvcdjE3z3zJxH95jCZE90Nepu2zhc8147waI9vbw4gFYxyIXFv8T7QFpdI-ZLxEGMQ_nn-Oz6aYc8t-VZs_5hGOBDiM92RXRfF0p9A
references:
- https://blog.csdn.net/qq_36618918/article/details/135915705
- https://github.com/OracleNep/GlodonScan/blob/main/EXP.md
- https://github.com/OracleNep/GlodonScan
- https://cn-sec.com/archives/3451974.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ConfigService.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 广联达OA /EmailAccountOrgUserService.asmx 路径 usercode 参数存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yH4zavccVEx4DEsjvcia1555EodWHr_pVUb2-28TTm0RZA4ilqmCqvcdjE3z3zJxH95jCZE90Nepu2zhc8147waI9vbw4gFYxyIXFv8T7QFpdI-ZLxEGMQ_nn-Oz6aYc8t-VZs_5hGOBDiM92RXRfF0p9A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：广联达OA
- **收录日期**：2023-08-04
- **PoC 状态**：Not yet public

## 描述

广联达OA(linkworks) EmailAccountOrgUserService usercode参数存在sql注入，可对系统执行sql操作，获取数据库中的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_36618918/article/details/135915705
- https://github.com/OracleNep/GlodonScan/blob/main/EXP.md
- https://github.com/OracleNep/GlodonScan
- https://cn-sec.com/archives/3451974.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%B9%BF%E8%81%94%E8%BE%BEOA/%E5%B9%BF%E8%81%94%E8%BE%BEOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ConfigService.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
