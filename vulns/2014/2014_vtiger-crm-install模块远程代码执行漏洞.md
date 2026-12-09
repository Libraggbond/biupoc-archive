---
title: Vtiger CRM Install模块远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Vtiger CRM
published: '2014-11-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1DxehGCgmvam6gAw_D2ziDOkUUUlghRj8sAxRK4hptTeCpuywiLMh7PU_VBScc4TYebjvEwWDH_qhklAONBSl9Fme-NNLBr9iXa0
references:
- https://cve.imfht.com/detail/CVE-2014-2268
- https://www.exploit-db.com/exploits/32794
- https://qkl.seebug.org/vuldb/ssvid-62202
- http://www.linuxidc.com/Linux/2014-04/100217.htm
- https://www.cvedetails.com/cve/CVE-2014-2268/
- https://vuldb.com/?id.72880
- https://www.rapid7.com/db/modules/exploit/multi/http/vtiger_install_rce/
- https://cve.imfht.com/analysis-public/CVE-2014-2268
---

# Vtiger CRM Install模块远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1DxehGCgmvam6gAw_D2ziDOkUUUlghRj8sAxRK4hptTeCpuywiLMh7PU_VBScc4TYebjvEwWDH_qhklAONBSl9Fme-NNLBr9iXa0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Vtiger CRM
- **收录日期**：2014-11-16
- **PoC 状态**：Not yet public

## 描述

Vtiger CRM是美国Vtiger公司的一套基于SugarCRM开发的客户关系管理系统（CRM），它提供管理、收集、分析客户信息等功能。Install Module是其中的一个安装模块。 Vtiger CRM 6.0版本的Install模块中的views/Index.php脚本中存在安全漏洞，该漏洞源于程序没有正确限制访问权限。远程攻击者可通过发送包含X-Requested-With HTTP头设置的请求利用该漏洞重装应用程序。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2014-2268
- https://www.exploit-db.com/exploits/32794
- https://qkl.seebug.org/vuldb/ssvid-62202
- http://www.linuxidc.com/Linux/2014-04/100217.htm
- https://www.cvedetails.com/cve/CVE-2014-2268/
- https://vuldb.com/?id.72880
- https://www.rapid7.com/db/modules/exploit/multi/http/vtiger_install_rce/
- https://cve.imfht.com/analysis-public/CVE-2014-2268
