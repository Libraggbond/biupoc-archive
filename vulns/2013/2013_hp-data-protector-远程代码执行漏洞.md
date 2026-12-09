---
title: HP Data Protector 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: hp
product: HP Data Protector
published: '2013-06-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yYV5vwREwvzCB-InjyN7jcs_rjKyxBrYLLdbzeWSnDyIpl5Mz8neqwz8JjMTSnmrGlgp7ABME4Qx6dn6jtpaMsrUf7Ns
references:
- https://zone.ci/aliyun/ali_nvd/185740.html
- https://www.tenablecloud.cn/plugins/nessus/57862
- https://www1.szu.edu.cn/nc/view.asp?id=250
- https://github.com/adipinto/HP-Data-Protector-RCE/blob/master/hp_data_protector_rce.py
- https://r0yanx.com/2019/09/03/HP-Data-Protector%E6%BC%8F%E6%B4%9E%E5%88%A9%E7%94%A8%E8%AE%B0%E5%BD%95/
- https://avd.aliyun.com/detail?id=AVD-2011-3159
- https://cve.imfht.com/detail/CVE-2011-1864
- https://www.tenable.com/plugins/nessus/66849
- https://www.nsfocus.net/vulndb/16414
- http://www.linuxidc.com/Linux/2013-06/85563.htm
- https://www.exploit-db.com/exploits/35961
- https://github.com/adipinto/HP-Data-Protector-RCE
- https://nvd.nist.gov/vuln/detail/CVE-2014-2623
- http://zone.ci/aliyun/ali_nvd/202298.html
- https://pentest-tools.com/vulnerabilities-exploits/hp-openview-storage-data-protector-client-exec-cmd-rce-vulnerability_15839
- https://www.tenablecloud.cn/plugins/nessus/66849
- https://support.hpe.com/hpsc/doc/public/display?docLocale=en_US&docId=emr_na-hpesbgn03732en_us
- https://www.rapid7.com/db/modules/exploit/linux/misc/hp_data_protector_cmd_exec/
- https://www.tenable.com/plugins/nessus/53641
- https://www.exploit-db.com/exploits/39858
- https://support.hpe.com/hpesc/public/docDisplay?docId=c04373818&docLocale=en_US
- https://www.helpnetsecurity.com/2016/04/25/critical-flaws-hp-data-protector/
---

# HP Data Protector 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yYV5vwREwvzCB-InjyN7jcs_rjKyxBrYLLdbzeWSnDyIpl5Mz8neqwz8JjMTSnmrGlgp7ABME4Qx6dn6jtpaMsrUf7Ns) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：HP Data Protector
- **收录日期**：2013-06-06
- **PoC 状态**：Not yet public

## 描述

HPE Data Protector是美国惠普企业（Hewlett Packard Enterprise，HPE）公司的一套统一数据保护解决方案。该方案通过利用智能数据管理方法，保护跨所有物理和虚拟环境的数据，提供三方（应用源、备用服务器和目标设备）重复数据删除功能。 HP Data Protector中存在远程代码执行漏洞。攻击者可利用该漏洞在用户运行的受影响上下文中执行任意代码，也可能造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/185740.html
- https://www.tenablecloud.cn/plugins/nessus/57862
- https://www1.szu.edu.cn/nc/view.asp?id=250
- https://github.com/adipinto/HP-Data-Protector-RCE/blob/master/hp_data_protector_rce.py
- https://r0yanx.com/2019/09/03/HP-Data-Protector%E6%BC%8F%E6%B4%9E%E5%88%A9%E7%94%A8%E8%AE%B0%E5%BD%95/
- https://avd.aliyun.com/detail?id=AVD-2011-3159
- https://cve.imfht.com/detail/CVE-2011-1864
- https://www.tenable.com/plugins/nessus/66849
- https://www.nsfocus.net/vulndb/16414
- http://www.linuxidc.com/Linux/2013-06/85563.htm
- https://www.exploit-db.com/exploits/35961
- https://github.com/adipinto/HP-Data-Protector-RCE
- https://nvd.nist.gov/vuln/detail/CVE-2014-2623
- http://zone.ci/aliyun/ali_nvd/202298.html
- https://pentest-tools.com/vulnerabilities-exploits/hp-openview-storage-data-protector-client-exec-cmd-rce-vulnerability_15839
- https://www.tenablecloud.cn/plugins/nessus/66849
- https://support.hpe.com/hpsc/doc/public/display?docLocale=en_US&docId=emr_na-hpesbgn03732en_us
- https://www.rapid7.com/db/modules/exploit/linux/misc/hp_data_protector_cmd_exec/
- https://www.tenable.com/plugins/nessus/53641
- https://www.exploit-db.com/exploits/39858
- https://support.hpe.com/hpesc/public/docDisplay?docId=c04373818&docLocale=en_US
- https://www.helpnetsecurity.com/2016/04/25/critical-flaws-hp-data-protector/
