---
title: Apache Struts 任意代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: apache
product: Apache Struts
published: '2016-04-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Dp2Gc5J_AsIB9-_jEq56Ak5CIGKgthhm2dxn0kqVO2JkAqpJyjebIPE-uwTj6ZrjHt1w2qbnTeEv7-FVjYCpXVU
references:
- https://www.cnblogs.com/milantgh/p/5440409.html
- https://www.secrss.com/articles/24780
- https://blog.csdn.net/Myon5/article/details/136633267
- https://oopsdc.com/post/apache%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://cloud.tencent.com/developer/article/2480487
- https://www.anquanke.com/post/id/266386
- http://xxc.snnu.edu.cn/info/1026/3622.htm
- https://blog.nsfocus.net/apache-struts2-remote-code-execution-vulnerability-analysis-program/
- https://zone.huoxian.cn/d/1239-apache-struts2
- https://echozt.github.io/posts/fd38.html
- https://stack.chaitin.com/vuldb/detail/2ebea6be-7831-4617-a3da-84511c0e67f9
- https://nic.xaut.edu.cn/info/11846/332205.htm
- https://xygeni.io/zh-CN/blog/understanding-cve-2023-50164-exploit/
- https://nic.gpnu.edu.cn/info/1014/1954.htm
- https://www.seqrite.com/zh-CN/blog/cve-2017-9805-apache-struts-2-remote-code-execution-vulnerability/
- https://developer.aliyun.com/article/504138
- https://xxwl.ncu.edu.cn/info/1005/4449.htm
- https://blog.qualys.com/vulnerabilities-threat-research/2024/12/16/critical-apache-struts-file-upload-vulnerability-cve-2024-53677-risks-implications-and-enterprise-countermeasures
- https://www.endorlabs.com/learn/remote-code-execution-vulnerabilities-in-apache-struts
- https://nvd.nist.gov/vuln/detail/cve-2017-5638
---

# Apache Struts 任意代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Dp2Gc5J_AsIB9-_jEq56Ak5CIGKgthhm2dxn0kqVO2JkAqpJyjebIPE-uwTj6ZrjHt1w2qbnTeEv7-FVjYCpXVU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Apache Struts
- **收录日期**：2016-04-13
- **PoC 状态**：Not yet public

## 描述

Apache Struts是美国阿帕奇（Apache）软件基金会负责维护的一个开源项目，是一套用于创建企业级Java Web应用的开源MVC框架，主要提供两个版本框架产品，Struts 1和Struts 2。 Apache Struts 2.3.28之前2.x版本中存在安全漏洞，该漏洞源于程序对属性值执行双重判断。远程攻击者可借助tag属性中的‘%{}’序列利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/milantgh/p/5440409.html
- https://www.secrss.com/articles/24780
- https://blog.csdn.net/Myon5/article/details/136633267
- https://oopsdc.com/post/apache%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://cloud.tencent.com/developer/article/2480487
- https://www.anquanke.com/post/id/266386
- http://xxc.snnu.edu.cn/info/1026/3622.htm
- https://blog.nsfocus.net/apache-struts2-remote-code-execution-vulnerability-analysis-program/
- https://zone.huoxian.cn/d/1239-apache-struts2
- https://echozt.github.io/posts/fd38.html
- https://stack.chaitin.com/vuldb/detail/2ebea6be-7831-4617-a3da-84511c0e67f9
- https://nic.xaut.edu.cn/info/11846/332205.htm
- https://xygeni.io/zh-CN/blog/understanding-cve-2023-50164-exploit/
- https://nic.gpnu.edu.cn/info/1014/1954.htm
- https://www.seqrite.com/zh-CN/blog/cve-2017-9805-apache-struts-2-remote-code-execution-vulnerability/
- https://developer.aliyun.com/article/504138
- https://xxwl.ncu.edu.cn/info/1005/4449.htm
- https://blog.qualys.com/vulnerabilities-threat-research/2024/12/16/critical-apache-struts-file-upload-vulnerability-cve-2024-53677-risks-implications-and-enterprise-countermeasures
- https://www.endorlabs.com/learn/remote-code-execution-vulnerabilities-in-apache-struts
- https://nvd.nist.gov/vuln/detail/cve-2017-5638
