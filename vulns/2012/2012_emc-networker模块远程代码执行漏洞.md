---
title: EMC NetWorker模块远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: EMC NetWorker
published: '2012-10-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/P3aM4tSIA3MNXoei3cI6LKceqNseaEwo7kWpM_nUHf0dKJ5Upr65bnztPttfHiWdtlp2mCi4iUQV5r1DOfK0ai9V8ElgAw
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2012-5774
- https://cve.imfht.com/detail/CVE-2012-2290
- https://zone.ci/aliyun/ali_nvd/206064.html
- https://www.tenable.com/plugins/nessus/172033
- https://nvd.nist.gov/vuln/detail/CVE-2023-24576
- https://www.dell.com/support/kbdoc/en-us/000208258/dsa-2023-041-dell-networker-security-update-for-nsrdump-vulnerability
- https://github.com/qkaiser/networker-pocs
- https://www.sentinelone.com/vulnerability-database/cve-2023-24576/
- https://quentinkaiser.be/security/2021/06/12/emc-networker-rce/
---

# EMC NetWorker模块远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/P3aM4tSIA3MNXoei3cI6LKceqNseaEwo7kWpM_nUHf0dKJ5Upr65bnztPttfHiWdtlp2mCi4iUQV5r1DOfK0ai9V8ElgAw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：EMC NetWorker
- **收录日期**：2012-10-19
- **PoC 状态**：Not yet public

## 描述

EMC NetWorker是美国易安信（EMC）公司的一套统一备份和恢复软件。该软件提供备份与恢复、消除重复数据、备份报告等功能。 Microsoft Applications中的EMC NetWorker模块中存在漏洞。可被恶意任意利用，本地攻击者利用该漏洞泄露潜在的敏感信息并控制受影响系统。某些信道通信过程中NMM客户端存在错误 ，攻击者可利用该漏洞在TCP上提交未授权的特制的消息。成功的利用此漏洞可执行任意代码。2.2.1、2.3早期版本至build 122、2.4早期至build 375版本中存在漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2012-5774
- https://cve.imfht.com/detail/CVE-2012-2290
- https://zone.ci/aliyun/ali_nvd/206064.html
- https://www.tenable.com/plugins/nessus/172033
- https://nvd.nist.gov/vuln/detail/CVE-2023-24576
- https://www.dell.com/support/kbdoc/en-us/000208258/dsa-2023-041-dell-networker-security-update-for-nsrdump-vulnerability
- https://github.com/qkaiser/networker-pocs
- https://www.sentinelone.com/vulnerability-database/cve-2023-24576/
- https://quentinkaiser.be/security/2021/06/12/emc-networker-rce/
