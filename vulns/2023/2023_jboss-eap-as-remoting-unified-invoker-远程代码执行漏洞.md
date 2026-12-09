---
title: JBOSS EAP/AS Remoting Unified Invoker 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: JBOSS EAP AS Remoting Unified Invoker
published: '2023-07-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iHqsdr7ThV2_pyljz0ZZlV846CHeP8UjH4YgwqIVvHl5fb2fHSbiKuCSNIVH3191APo1QgezneBLtJUZgwsFaf_RQWla5A06PGTvvDqWz2F9MjiZtEQws4s
references:
- https://www.rapid7.com/db/modules/exploit/multi/misc/jboss_remoting_unified_invoker_rce/
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/multi/misc/jboss_remoting_unified_invoker_rce.rb
- https://y4er.com/posts/jboss-4446-rce-and-rpc-echo-response/
- https://jspin.re/jboss-eap-as-6-rce-a-little-bit-beyond-xac-xed/
- https://www.infosecmatter.com/metasploit-module-library/?mm=exploit/multi/misc/jboss_remoting_unified_invoker_rce
- https://www.rapid7.com/blog/post/2022/07/15/metasploit-weekly-wrap-up-166/
- https://www.youtube.com/watch?v=1vnV-NGOxTs
- http://www.bmth666.cn/2023/02/21/JBoss%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/index.html
---

# JBOSS EAP/AS Remoting Unified Invoker 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iHqsdr7ThV2_pyljz0ZZlV846CHeP8UjH4YgwqIVvHl5fb2fHSbiKuCSNIVH3191APo1QgezneBLtJUZgwsFaf_RQWla5A06PGTvvDqWz2F9MjiZtEQws4s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：JBOSS EAP AS Remoting Unified Invoker
- **收录日期**：2023-07-13
- **PoC 状态**：Not yet public

## 描述

具有对 JBOSS EAP/AS 版本 6.x 及以下 Remoting Unified Invoker 接口的网络访问权限的未经身份验证的攻击者可以将序列化对象发送到该接口，以在易受攻击的主机上执行代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.rapid7.com/db/modules/exploit/multi/misc/jboss_remoting_unified_invoker_rce/
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/multi/misc/jboss_remoting_unified_invoker_rce.rb
- https://y4er.com/posts/jboss-4446-rce-and-rpc-echo-response/
- https://jspin.re/jboss-eap-as-6-rce-a-little-bit-beyond-xac-xed/
- https://www.infosecmatter.com/metasploit-module-library/?mm=exploit/multi/misc/jboss_remoting_unified_invoker_rce
- https://www.rapid7.com/blog/post/2022/07/15/metasploit-weekly-wrap-up-166/
- https://www.youtube.com/watch?v=1vnV-NGOxTs
- http://www.bmth666.cn/2023/02/21/JBoss%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/index.html
