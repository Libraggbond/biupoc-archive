---
title: HP OpenView Network Node Manager未明远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: HP OpenView Network Node Manager
published: '2010-05-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QZi-SMe_bFXgVpvATH_Av9zsW6zSFIRjECSPtZm3tmTpaG5zafX4Xsl9pAWMt9pirS_csWu1ZBkjaALzseaIpp8eizJaZiQAIdIsWvGT36SM7rXgSmpwYyg
references:
- https://vulners.com/seebug/SSV:4732
- https://www.hkcert.org/tc/security-bulletin/hp-openview-network-node-manager-remote-code-execution-vulnerability
- https://cve.imfht.com/detail/CVE-2010-1552
- https://www.cnvd.org.cn/flaw/show/CNVD-2009-5904
- https://support.hpe.com/hpesc/public/docDisplay?docId=c01950877&docLocale=en_US
- https://www.exploit-db.com/exploits/1188
- https://zone.ci/aliyun/ali_nvd/212029.html
- https://www.hkcert.org/tc/security-bulletin/hpopenview-nnm-unspecified-remote-code-execution-vulnerability
- https://www.tenable.com/plugins/nessus/51645
- https://vulners.com/seebug/SSV:4733
- https://nvd.nist.gov/vuln/detail/CVE-2005-2773
- https://www.exploit-db.com/exploits/17041
- https://www.hkcert.org/security-bulletin/hp-openview-network-node-manager-remote-code-execution-vulnerability
- https://www.tenable.com/plugins/nessus/58516
---

# HP OpenView Network Node Manager未明远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QZi-SMe_bFXgVpvATH_Av9zsW6zSFIRjECSPtZm3tmTpaG5zafX4Xsl9pAWMt9pirS_csWu1ZBkjaALzseaIpp8eizJaZiQAIdIsWvGT36SM7rXgSmpwYyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：HP OpenView Network Node Manager
- **收录日期**：2010-05-14
- **PoC 状态**：Not yet public

## 描述

HP OpenView Network Node Manager是一款网络节点管理程序。 HP OpenView Network Node Manager (OV NNM)的Network Monitor中，netmon.exe程序ov.dll的_OVParseLLA存在基于堆栈的缓冲区溢出，远程攻击者可以通过sel参数执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://vulners.com/seebug/SSV:4732
- https://www.hkcert.org/tc/security-bulletin/hp-openview-network-node-manager-remote-code-execution-vulnerability
- https://cve.imfht.com/detail/CVE-2010-1552
- https://www.cnvd.org.cn/flaw/show/CNVD-2009-5904
- https://support.hpe.com/hpesc/public/docDisplay?docId=c01950877&docLocale=en_US
- https://www.exploit-db.com/exploits/1188
- https://zone.ci/aliyun/ali_nvd/212029.html
- https://www.hkcert.org/tc/security-bulletin/hpopenview-nnm-unspecified-remote-code-execution-vulnerability
- https://www.tenable.com/plugins/nessus/51645
- https://vulners.com/seebug/SSV:4733
- https://nvd.nist.gov/vuln/detail/CVE-2005-2773
- https://www.exploit-db.com/exploits/17041
- https://www.hkcert.org/security-bulletin/hp-openview-network-node-manager-remote-code-execution-vulnerability
- https://www.tenable.com/plugins/nessus/58516
