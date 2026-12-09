---
title: D-Link DIR-645 命令注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: d-link
product: D-Link DIR-645
published: '2025-09-22 00:22:31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zb9fzeS-Lz_B6-fMKAIb49jmDTCOxeW1bHg1sxO1P9RvV5KVhRKL85VEdwIHnfAL9HWOr7t8NtC-kORF
references:
- https://www.anquanke.com/post/id/178279
- https://blog.csdn.net/yalecaltech/article/details/117299537
- https://nosec.org/m/share/4844.html
- https://www.cnvd.org.cn/patchInfo/show/55727
- https://bbs.kanxue.com/thread-224917.htm
- https://cloud.tencent.com/developer/article/2483211
- https://www.exploit-db.com/exploits/24956
- http://www.cnvd.org.cn/patchInfo/show/33191
- https://helpcenter.trendmicro.com/en-us/article/tmka-20701
- https://www.rapid7.com/db/modules/exploit/linux/http/dlink_diagnostic_exec_noauth/
- https://nvd.nist.gov/vuln/detail/cve-2015-2051
- https://github.com/threat9/routersploit/blob/master/routersploit/modules/exploits/routers/dlink/dir_645_815_rce.py
---

# D-Link DIR-645 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zb9fzeS-Lz_B6-fMKAIb49jmDTCOxeW1bHg1sxO1P9RvV5KVhRKL85VEdwIHnfAL9HWOr7t8NtC-kORF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：D-Link DIR-645
- **收录日期**：2025-09-22 00:22:31
- **PoC 状态**：Not yet public

## 描述

D-Link DIR-645是中国友讯（D-Link）公司的一款无线路由器。 D-Link DIR-645 105B01版本存在命令注入漏洞，该漏洞源于对文件/soap.cgi中参数service的错误操作，可能导致远程命令注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.anquanke.com/post/id/178279
- https://blog.csdn.net/yalecaltech/article/details/117299537
- https://nosec.org/m/share/4844.html
- https://www.cnvd.org.cn/patchInfo/show/55727
- https://bbs.kanxue.com/thread-224917.htm
- https://cloud.tencent.com/developer/article/2483211
- https://www.exploit-db.com/exploits/24956
- http://www.cnvd.org.cn/patchInfo/show/33191
- https://helpcenter.trendmicro.com/en-us/article/tmka-20701
- https://www.rapid7.com/db/modules/exploit/linux/http/dlink_diagnostic_exec_noauth/
- https://nvd.nist.gov/vuln/detail/cve-2015-2051
- https://github.com/threat9/routersploit/blob/master/routersploit/modules/exploits/routers/dlink/dir_645_815_rce.py
