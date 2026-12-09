---
title: Apache Struts OGNL表达式注入漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: apache
product: Apache Struts
published: '2013-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4uxzKGqfld_GOCbNRwWGEeAxG3tcb4hBUPObzUM4kk1cWCLQLmwibQIF0sGYkalFFE_OY-LVqGf_tvCJtrj6
references:
- https://zhuanlan.zhihu.com/p/666252225
- https://www.cnblogs.com/17bdw/p/10569117.html
- https://rivers.chaitin.cn/blog/cq94l4h0lnechd243l00
- https://www.ch35tnut.com/zh-cn/vulnerability/cve-2020-17530-apache-struts-ognl-rce/
- https://developer.aliyun.com/article/1160444
- https://www.4hou.com/posts/K6nl
- https://milkfr.github.io/%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/2019/04/02/analysis-struts2-ognl-rce-3/
- https://www.51cto.com/article/629487.html
- https://nosec.org/m/share/2354.html
- https://blog.csdn.net/qq_68163788/article/details/139815491
- https://blog.qualys.com/vulnerabilities-threat-research/2021/09/21/apache-struts-2-double-ognl-evaluation-vulnerability-cve-2020-17530
- https://www.blackduck.com/blog/cve-2017-5638-apache-struts-vulnerability-explained.html
- https://struts.apache.org/security/
- https://pentest-tools.com/blog/exploiting-ognl-injection-in-apache-struts
---

# Apache Struts OGNL表达式注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4uxzKGqfld_GOCbNRwWGEeAxG3tcb4hBUPObzUM4kk1cWCLQLmwibQIF0sGYkalFFE_OY-LVqGf_tvCJtrj6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Apache Struts
- **收录日期**：2013-07-17
- **PoC 状态**：Not yet public

## 描述

Apache Struts是美国阿帕奇（Apache）软件基金会负责维护的一个开源项目，是一套用于创建企业级Java Web应用的开源MVC框架，主要提供两个版本框架产品，Struts 1和Struts 2。 Apache Struts 2.0.0至2.3.14.2版本中存在远程命令执行漏洞。远程攻击者可借助带有‘${}’和‘%{}’序列值（可导致判断OGNL代码两次）的请求，利用该漏洞执行任意OGNL代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/666252225
- https://www.cnblogs.com/17bdw/p/10569117.html
- https://rivers.chaitin.cn/blog/cq94l4h0lnechd243l00
- https://www.ch35tnut.com/zh-cn/vulnerability/cve-2020-17530-apache-struts-ognl-rce/
- https://developer.aliyun.com/article/1160444
- https://www.4hou.com/posts/K6nl
- https://milkfr.github.io/%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/2019/04/02/analysis-struts2-ognl-rce-3/
- https://www.51cto.com/article/629487.html
- https://nosec.org/m/share/2354.html
- https://blog.csdn.net/qq_68163788/article/details/139815491
- https://blog.qualys.com/vulnerabilities-threat-research/2021/09/21/apache-struts-2-double-ognl-evaluation-vulnerability-cve-2020-17530
- https://www.blackduck.com/blog/cve-2017-5638-apache-struts-vulnerability-explained.html
- https://struts.apache.org/security/
- https://pentest-tools.com/blog/exploiting-ognl-injection-in-apache-struts
