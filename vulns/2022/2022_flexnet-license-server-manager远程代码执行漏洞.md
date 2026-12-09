---
title: FlexNet License Server Manager远程代码执行漏洞
cve: ''
severity: 严重
type: 路径遍历
vendor: flexera
product: FlexNet
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o_eWzWKyq4bYz3E-Xh_OqhGhGS-5AeQtIz85xOSnBlzBgglIH9NFgLE1qryV-xMPeLAIt5wjtYT_kWxgob5Z68MlEqfOL75pv9pUl7E3OjMh
references:
- https://www.zerodayinitiative.com/advisories/ZDI-12-052/
- https://www.openlm.com/blog/flexnet-vulnerability-lmgrd-remote-code-execution/
- https://blog.jtbworld.com/2011/07/flexnet-license-server-manager-lmadmin.html
- https://www.exploit-db.com/exploits/18877
- https://www.tenable.com/plugins/nessus/58273
- https://www.exploit-db.com/exploits/18915
- https://community.flexera.com/s/article/remote-code-execution-vulnerability-remediated-in-lmadmin
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-05665
- https://www.autodesk.com.cn/support/technical/article/caas/sfdcarticles/sfdcarticles/CHS/Urgent-update-required-for-Network-License-Manager-11-16-1-0-and-earlier.html
- https://www.rapid7.com/db/modules/exploit/windows/license/flexnet_lmgrd_bof/
---

# FlexNet License Server Manager远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o_eWzWKyq4bYz3E-Xh_OqhGhGS-5AeQtIz85xOSnBlzBgglIH9NFgLE1qryV-xMPeLAIt5wjtYT_kWxgob5Z68MlEqfOL75pv9pUl7E3OjMh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：路径遍历
- **影响产品**：FlexNet
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Flexnet License Server中存在代码执行漏洞。该漏洞位于监听在TCP端口27000上的license server manager中，远程攻击者可利用该漏洞影响服务器上记录文件的储存和加载，可利用目录遍历问题和一些文件的重命名漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.zerodayinitiative.com/advisories/ZDI-12-052/
- https://www.openlm.com/blog/flexnet-vulnerability-lmgrd-remote-code-execution/
- https://blog.jtbworld.com/2011/07/flexnet-license-server-manager-lmadmin.html
- https://www.exploit-db.com/exploits/18877
- https://www.tenable.com/plugins/nessus/58273
- https://www.exploit-db.com/exploits/18915
- https://community.flexera.com/s/article/remote-code-execution-vulnerability-remediated-in-lmadmin
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-05665
- https://www.autodesk.com.cn/support/technical/article/caas/sfdcarticles/sfdcarticles/CHS/Urgent-update-required-for-Network-License-Manager-11-16-1-0-and-earlier.html
- https://www.rapid7.com/db/modules/exploit/windows/license/flexnet_lmgrd_bof/
