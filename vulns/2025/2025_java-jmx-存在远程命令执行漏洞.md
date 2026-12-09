---
title: Java JMX 存在远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Java JMX
published: '2025-07-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XJ6Lswhg8aHlovIWTWT1SAqGFPRpnKDSIYC-5GXTGBI-6ZuDGuivnJxyJ5VgplCyjPSwjyciV-nknsFrC-SCRBrc
references:
- https://github.com/muphy1112/JMXMBeanShell
- https://www.anquanke.com/post/id/194126
- https://www.cnblogs.com/0x28/p/15685164.html
- https://cloud.tencent.com/developer/article/2479721
- https://zhuanlan.zhihu.com/p/578508105
- https://m.freebuf.com/articles/vuls/406400.html
- https://nosec.org/m/share/2544.html
- https://forum.90sec.com/t/topic/644
- https://www.liuhaihua.cn/archives/669228.html
- https://blog.0kami.cn/blog/2020/java-jmx-rmi-20200310/
- https://www.anquanke.com/post/id/200682
- https://y4er.com/posts/from-jmx-to-rce/
- https://mogwailabs.de/en/blog/2019/04/attacking-rmi-based-jmx-services/
- https://www.rapid7.com/db/modules/exploit/multi/misc/java_jmx_server/
- https://code-white.com/blog/2023-03-jmx-exploitation-revisited/
---

# Java JMX 存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XJ6Lswhg8aHlovIWTWT1SAqGFPRpnKDSIYC-5GXTGBI-6ZuDGuivnJxyJ5VgplCyjPSwjyciV-nknsFrC-SCRBrc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Java JMX
- **收录日期**：2025-07-31
- **PoC 状态**：Not yet public

## 描述

Java JMX 存在远程命令执行漏洞，攻击者可以利用该漏洞执行恶意命令，进而控制整个系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/muphy1112/JMXMBeanShell
- https://www.anquanke.com/post/id/194126
- https://www.cnblogs.com/0x28/p/15685164.html
- https://cloud.tencent.com/developer/article/2479721
- https://zhuanlan.zhihu.com/p/578508105
- https://m.freebuf.com/articles/vuls/406400.html
- https://nosec.org/m/share/2544.html
- https://forum.90sec.com/t/topic/644
- https://www.liuhaihua.cn/archives/669228.html
- https://blog.0kami.cn/blog/2020/java-jmx-rmi-20200310/
- https://www.anquanke.com/post/id/200682
- https://y4er.com/posts/from-jmx-to-rce/
- https://mogwailabs.de/en/blog/2019/04/attacking-rmi-based-jmx-services/
- https://www.rapid7.com/db/modules/exploit/multi/misc/java_jmx_server/
- https://code-white.com/blog/2023-03-jmx-exploitation-revisited/
