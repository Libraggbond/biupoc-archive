---
title: EMC M&R和ViPR SRM 目录遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: EMC M R和ViPR SRM
published: '2015-01-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qrS-kgncz60PUwW6dCJkB5o6ZrvV1bbYLfiLTawLCwKdrb4ZSMiR0SiP4NIAfje9yo7CUd6xVL2xzJBdKR_aSg
references:
- https://seclists.org/fulldisclosure/2017/Sep/51
- https://cve.imfht.com/product/EMC%20ViPR%20SRM,%20EMC%20Storage%20M&R,%20EMC%20VNX%20M&R,%20EMC%20M&R%20(Watch4Net)%20for%20SAS%20Solution%20Packs
- https://seclists.org/fulldisclosure/2015/Mar/116
- https://nvd.nist.gov/vuln/detail/CVE-2015-0516
- https://www.exploit-db.com/exploits/36440
- https://cve.imfht.com/detail/CVE-2015-0516
- https://vulnerability.circl.lu/vuln/cnvd-2015-00643
- https://avd.aliyun.com/detail?id=AVD-2017-8007
- https://www.cve.org/CVERecord?id=CVE-2017-8007
---

# EMC M&R和ViPR SRM 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qrS-kgncz60PUwW6dCJkB5o6ZrvV1bbYLfiLTawLCwKdrb4ZSMiR0SiP4NIAfje9yo7CUd6xVL2xzJBdKR_aSg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：EMC M R和ViPR SRM
- **收录日期**：2015-01-21
- **PoC 状态**：Not yet public

## 描述

EMC M&R（又名Watch4Net）和ViPR SRM都是美国易安信（EMC）公司的产品。EMC M&R是一套为企业和运营商提供跨域性能和服务级别管理的软件解决方案。EMC ViPR SRM是一套存储资源管理软件。 EMC M&R 6.5u1之前版本和ViPR SRM 3.6.1之前版本中存在目录遍历漏洞。远程攻击者可借助特制的URL利用该漏洞读取任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://seclists.org/fulldisclosure/2017/Sep/51
- https://cve.imfht.com/product/EMC%20ViPR%20SRM,%20EMC%20Storage%20M&R,%20EMC%20VNX%20M&R,%20EMC%20M&R%20(Watch4Net)%20for%20SAS%20Solution%20Packs
- https://seclists.org/fulldisclosure/2015/Mar/116
- https://nvd.nist.gov/vuln/detail/CVE-2015-0516
- https://www.exploit-db.com/exploits/36440
- https://cve.imfht.com/detail/CVE-2015-0516
- https://vulnerability.circl.lu/vuln/cnvd-2015-00643
- https://avd.aliyun.com/detail?id=AVD-2017-8007
- https://www.cve.org/CVERecord?id=CVE-2017-8007
