---
title: Apache Struts 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: apache
product: Apache Struts
published: '2017-09-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QvMFY8xXFKDIRpA7iXLv5pQ5TVuYVfqEVId9VNQmRHof_mh-_hNafPQU3UpQyuYomsM9TvcpXFBB1REenVkyalw
references:
- https://www.cnblogs.com/sainet/p/15632039.html
- https://zhuanlan.zhihu.com/p/720493631
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-Struts-S2-066-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-50164.md
- https://cloud.tencent.com/developer/article/2433527
- https://it.ruc.edu.cn/wlaq/6a6b752e54c04534a8c1c5592acf56b2.htm
- https://nic.xaut.edu.cn/info/11846/332205.htm
- https://www.anquanke.com/post/id/246100
- https://blog.nsfocus.net/apache-struts2-remote-code-execution-vulnerability-analysis-program/
- https://www.h3c.com/cn/d_201606/930896_30003_0.htm
- https://zhuanlan.zhihu.com/p/10285648643
- https://blog.qualys.com/vulnerabilities-threat-research/2024/12/16/critical-apache-struts-file-upload-vulnerability-cve-2024-53677-risks-implications-and-enterprise-countermeasures
- https://nvd.nist.gov/vuln/detail/cve-2017-5638
- https://www.endorlabs.com/learn/remote-code-execution-vulnerabilities-in-apache-struts
- https://www.acunetix.com/vulnerabilities/web/apache-struts2-remote-code-execution-vulnerability/
- https://www.sonicwall.com/blog/apache-struts-path-traversal-to-rce-cve-2024-53677
---

# Apache Struts 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QvMFY8xXFKDIRpA7iXLv5pQ5TVuYVfqEVId9VNQmRHof_mh-_hNafPQU3UpQyuYomsM9TvcpXFBB1REenVkyalw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Apache Struts
- **收录日期**：2017-09-16
- **PoC 状态**：Not yet public

## 描述

Apache Struts是美国阿帕奇（Apache）软件基金会的一个开源项目，是一套用于创建企业级Java Web应用的开源MVC框架，主要提供两个版本框架产品，Struts 1和Struts 2。REST plugin是其中的一个处理传入URL请求的插件。 Apache Struts 2.5版本至2.5.12版本和2.1.2版本至2.3.33版本的REST插件存在远程代码执行漏洞。当Struts2通过REST插件使用XStream的实例xstreamhandler处理反序列化XML有效载荷时没有进行任何过滤，导致远程攻击者可以利用该漏洞构造恶意的XML内容，进而获取业务数据或服务器权限，执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/sainet/p/15632039.html
- https://zhuanlan.zhihu.com/p/720493631
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-Struts-S2-066-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-50164.md
- https://cloud.tencent.com/developer/article/2433527
- https://it.ruc.edu.cn/wlaq/6a6b752e54c04534a8c1c5592acf56b2.htm
- https://nic.xaut.edu.cn/info/11846/332205.htm
- https://www.anquanke.com/post/id/246100
- https://blog.nsfocus.net/apache-struts2-remote-code-execution-vulnerability-analysis-program/
- https://www.h3c.com/cn/d_201606/930896_30003_0.htm
- https://zhuanlan.zhihu.com/p/10285648643
- https://blog.qualys.com/vulnerabilities-threat-research/2024/12/16/critical-apache-struts-file-upload-vulnerability-cve-2024-53677-risks-implications-and-enterprise-countermeasures
- https://nvd.nist.gov/vuln/detail/cve-2017-5638
- https://www.endorlabs.com/learn/remote-code-execution-vulnerabilities-in-apache-struts
- https://www.acunetix.com/vulnerabilities/web/apache-struts2-remote-code-execution-vulnerability/
- https://www.sonicwall.com/blog/apache-struts-path-traversal-to-rce-cve-2024-53677
