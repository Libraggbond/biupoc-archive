---
title: Qualitor 未授权命令注入漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: qualitor
product: Qualitor
published: '2024-09-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o4im4_lPWMVUdVMeGXbKl6pdEU2iqgNzQmO-z6fV7DxJvw3mJiwLzqIJj-iwuQXZ347Fgl1Ij4BAclL0Tvex
references:
- https://nvd.nist.gov/vuln/detail/cve-2023-47253
- https://github.com/adysec/POC/blob/main/wpoc/Qualitor/Qualitor%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3processVariavel.php%E6%9C%AA%E6%8E%88%E6%9D%83%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(CVE-2023-47253).md
- https://ddpoc.com/DVB-2024-8252.html
- https://blog.csdn.net/xc_214/article/details/142614220
- https://avd.aliyun.com/detail?id=AVD-2023-47253
- https://github.com/OpenXP-Research/CVE-2023-47253
- https://pentest-tools.com/vulnerabilities-exploits/qualitor-820-remote-code-execution_23159
- https://www.tenable.com/cve/CVE-2023-47253
- https://cve.imfht.com/poc_detail/6a1175ca225d5aa13ab15dbec49fe30e3c64df4e
- https://github.com/yujiangxian/pocwiki/blob/main/Qualitor/QualitorprocessVariavel.php%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.unisyue.com/Service_Support/31/tzk/ldtz/2395.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://zhuanlan.zhihu.com/p/4249525215
---

# Qualitor 未授权命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o4im4_lPWMVUdVMeGXbKl6pdEU2iqgNzQmO-z6fV7DxJvw3mJiwLzqIJj-iwuQXZ347Fgl1Ij4BAclL0Tvex) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Qualitor
- **收录日期**：2024-09-25
- **PoC 状态**：Not yet public

## 描述

Qualitor是一个用于软件测试和质量保证的工具，通常用于管理测试用例、缺陷跟踪和测试报告等功能。它帮助团队提高软件质量，确保产品按预期运行。Qualitor8.20及之前版本存在命令注入漏洞,远程攻击者可利用该漏洞通过PHP代码执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/cve-2023-47253
- https://github.com/adysec/POC/blob/main/wpoc/Qualitor/Qualitor%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3processVariavel.php%E6%9C%AA%E6%8E%88%E6%9D%83%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(CVE-2023-47253).md
- https://ddpoc.com/DVB-2024-8252.html
- https://blog.csdn.net/xc_214/article/details/142614220
- https://avd.aliyun.com/detail?id=AVD-2023-47253
- https://github.com/OpenXP-Research/CVE-2023-47253
- https://pentest-tools.com/vulnerabilities-exploits/qualitor-820-remote-code-execution_23159
- https://www.tenable.com/cve/CVE-2023-47253
- https://cve.imfht.com/poc_detail/6a1175ca225d5aa13ab15dbec49fe30e3c64df4e
- https://github.com/yujiangxian/pocwiki/blob/main/Qualitor/QualitorprocessVariavel.php%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.unisyue.com/Service_Support/31/tzk/ldtz/2395.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://zhuanlan.zhihu.com/p/4249525215
