---
title: Olaf Noehring的Search Engine Project 'pagenavigation.php' PHP远程文件包含漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Gin
published: '2006-08-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3Bdq9cejByus44uM-ywLWLm4zVctJXiX45lDawq7JAoQBvZdlQMDHNIlY4sNobQ00su2ao_TNdecREaN9blPzHpBMtAulmnOBW8_0fPGTT4CZUgvSIIMOi9g_M6t4NQ1Mi7HJ0mCrDBQUL5X3cj_kZs
references: []
---

# Olaf Noehring的Search Engine Project 'pagenavigation.php' PHP远程文件包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3Bdq9cejByus44uM-ywLWLm4zVctJXiX45lDawq7JAoQBvZdlQMDHNIlY4sNobQ00su2ao_TNdecREaN9blPzHpBMtAulmnOBW8_0fPGTT4CZUgvSIIMOi9g_M6t4NQ1Mi7HJ0mCrDBQUL5X3cj_kZs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Gin
- **收录日期**：2006-08-11
- **PoC 状态**：Not yet public

## 描述

Olaf Noehring的Search Engine Project (TSEP) 0.942版本搜索软件存在PHP远程文件包含漏洞，远程攻击者可借助提交到pagenavigation.php脚本的tsep_config[absPath]参数中的URL执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
