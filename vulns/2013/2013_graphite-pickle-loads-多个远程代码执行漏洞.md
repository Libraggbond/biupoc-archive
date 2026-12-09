---
title: Graphite ‘pickle.loads()’ 多个远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: graphite_project
product: Graphite
published: '2013-09-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ffWXX61TTsPXMDTSfpbC96QK_yUEBTAcj3Xe8bs-XzZX0KssS7So6LguTcRt32LMFHNIsiBUbJh6t_tsJmge9BcfISNRGwo--mCEVyPa0pu3AEiG_zim
references:
- https://cve.imfht.com/detail/CVE-2013-5942
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=1510
- http://202.112.51.190:8080/vulns/257?view=database
- https://zone.ci/aliyun/ali_nonvd/270153.html
- https://www.miggo.io/vulnerability-database/cve/CVE-2013-5093
- https://www.exploit-db.com/exploits/27752
- https://www.rapid7.com/db/modules/exploit/unix/webapp/graphite_pickle_exec/
- https://github.com/advisories/GHSA-ch3j-w953-hfcm
- https://advisories.gitlab.com/pypi/graphite-web/CVE-2013-5942/
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:MISC:GRAPHITE-RCE.html
- https://cve.imfht.com/detail/CVE-2013-5942?lang=en
---

# Graphite ‘pickle.loads()’ 多个远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ffWXX61TTsPXMDTSfpbC96QK_yUEBTAcj3Xe8bs-XzZX0KssS7So6LguTcRt32LMFHNIsiBUbJh6t_tsJmge9BcfISNRGwo--mCEVyPa0pu3AEiG_zim) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Graphite
- **收录日期**：2013-09-27
- **PoC 状态**：Not yet public

## 描述

Graphite是一套使用Python语言编写、采用Django框架的企业级开源系统监控工具（数据绘图），它通过第三方工具或插件进行数据收集、统计，最后完成数据绘图。 Graphite 0.9.5至0.9.10版本中存在漏洞，该漏洞源于程序不安全地使用了备用Python模块。远程攻击者可借助与(1) remote_storage.py，(2) storage.py，(3) render/datalib.py，以及(4) whitelist/views.py有关的特制的序列化对象，从而利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2013-5942
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=1510
- http://202.112.51.190:8080/vulns/257?view=database
- https://zone.ci/aliyun/ali_nonvd/270153.html
- https://www.miggo.io/vulnerability-database/cve/CVE-2013-5093
- https://www.exploit-db.com/exploits/27752
- https://www.rapid7.com/db/modules/exploit/unix/webapp/graphite_pickle_exec/
- https://github.com/advisories/GHSA-ch3j-w953-hfcm
- https://advisories.gitlab.com/pypi/graphite-web/CVE-2013-5942/
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:MISC:GRAPHITE-RCE.html
- https://cve.imfht.com/detail/CVE-2013-5942?lang=en
