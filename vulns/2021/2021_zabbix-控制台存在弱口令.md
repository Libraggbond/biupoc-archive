---
title: Zabbix 控制台存在弱口令
cve: ''
severity: 高危
type: 弱口令
vendor: zabbix
product: Zabbix
published: '2021-03-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/71UEsZCdKsyfo_kt-Dipjz_Q-C3jfVLGQlTMzAq42LLkz5yzWLlswMTH0Sc6GEBxWlGPt9w6sOfolw
references:
- https://blog.csdn.net/tladagio/article/details/117454521
- https://zone.ci/aliyun/ali_nonvd/247286.html
- https://developer.aliyun.com/article/511386
- https://qkl.seebug.org/vuldb/ssvid-91255
- https://www.cnblogs.com/NBeveryday/p/17407305.html
- https://cloud.tencent.com/developer/article/1586454
- https://github.com/hsltz/zabbix_gui_scanner
- https://www.ctfiot.com/102266.html
- https://blog.csdn.net/cjstang/article/details/125520538
- https://lcx.cc/post/4587/
- https://www.cnblogs.com/douyi/p/11729509.html
- https://cn-sec.com/archives/2393523.html
- https://cloud.tencent.com/developer/article/1585423
- https://www.zabbix.com/documentation/current/en/manual/quickstart/login
- https://medium.com/@24bkdoor/how-exposed-zabbix-credentials-can-lead-to-total-system-compromise-ce6841e01462
- https://blog.cyberadvisors.com/technical-blog/blog/take-over-situations-part-1-zabbix
- https://www.tenable.com/plugins/nessus/70838
---

# Zabbix 控制台存在弱口令

> 数据来源：[BiuPoC](https://poc.biu.life/ti/71UEsZCdKsyfo_kt-Dipjz_Q-C3jfVLGQlTMzAq42LLkz5yzWLlswMTH0Sc6GEBxWlGPt9w6sOfolw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Zabbix
- **收录日期**：2021-03-15
- **PoC 状态**：Not yet public

## 描述

Zabbix 是一个基于 web 界面的提供分布式系统监视以及网络监视功能的企业级的开源解决方案。当Zabbix控制台在设置时使用了较为简单、容易被猜测的密码，或者没有修改初始默认密码（Zabbix默认的用户名和密码是Admin和zabbix）。这将使得攻击者可以轻易尝试各种可能的密码组合并成功登录系统，此后他们就可对系统拥有一定的控制权，甚至可能会导致敏感信息的泄露、数据损坏或者服务中断等问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/tladagio/article/details/117454521
- https://zone.ci/aliyun/ali_nonvd/247286.html
- https://developer.aliyun.com/article/511386
- https://qkl.seebug.org/vuldb/ssvid-91255
- https://www.cnblogs.com/NBeveryday/p/17407305.html
- https://cloud.tencent.com/developer/article/1586454
- https://github.com/hsltz/zabbix_gui_scanner
- https://www.ctfiot.com/102266.html
- https://blog.csdn.net/cjstang/article/details/125520538
- https://lcx.cc/post/4587/
- https://www.cnblogs.com/douyi/p/11729509.html
- https://cn-sec.com/archives/2393523.html
- https://cloud.tencent.com/developer/article/1585423
- https://www.zabbix.com/documentation/current/en/manual/quickstart/login
- https://medium.com/@24bkdoor/how-exposed-zabbix-credentials-can-lead-to-total-system-compromise-ce6841e01462
- https://blog.cyberadvisors.com/technical-blog/blog/take-over-situations-part-1-zabbix
- https://www.tenable.com/plugins/nessus/70838
