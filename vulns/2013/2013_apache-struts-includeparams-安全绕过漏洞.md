---
title: Apache Struts ‘includeParams’安全绕过漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: apache
product: Apache Struts
published: '2013-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4mrwHDoPQCVwxPtvSijCo2YgF1L8POtFyPC-c9SAIajD1PPn16pvmyOeO4XIe5_m_h4xa_wsbVdKvMYeNbdMXFJBHzIVqmE97ZDqEBWj
references:
- https://www.cnblogs.com/security4399/archive/2013/05/28/3104565.html
- https://www.cnblogs.com/security4399/archive/2013/05/25/3098618.html
- https://www.hkcert.org/tc/security-bulletin/apache-struts-ognl-expression-injection-vulnerability
- https://www.anquanke.com/post/id/266386
- https://www.secrss.com/articles/24780
- https://zone.huoxian.cn/d/1239-apache-struts2
- https://oopsdc.com/post/apache%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://www.rapid7.com/db/modules/exploit/multi/http/struts_include_params/
- https://www.exploit-db.com/exploits/25980
- https://tttang.com/archive/1583/
---

# Apache Struts ‘includeParams’安全绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4mrwHDoPQCVwxPtvSijCo2YgF1L8POtFyPC-c9SAIajD1PPn16pvmyOeO4XIe5_m_h4xa_wsbVdKvMYeNbdMXFJBHzIVqmE97ZDqEBWj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Apache Struts
- **收录日期**：2013-07-11
- **PoC 状态**：Not yet public

## 描述

Apache Struts是美国阿帕奇（Apache）软件基金会负责维护的一个开源项目，是一套用于创建企业级Java Web应用的开源MVC框架，主要提供两个版本框架产品，Struts 1和Struts 2。 Apache Struts 2.0.0至2.3.14.1版本中存在安全绕过漏洞，该漏洞源于程序没有充分处理用户提供的输入。攻击者可利用该漏洞以运行应用程序的用户权限控制服务器端的上下文对象，控制应用程序和底层计算机。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/security4399/archive/2013/05/28/3104565.html
- https://www.cnblogs.com/security4399/archive/2013/05/25/3098618.html
- https://www.hkcert.org/tc/security-bulletin/apache-struts-ognl-expression-injection-vulnerability
- https://www.anquanke.com/post/id/266386
- https://www.secrss.com/articles/24780
- https://zone.huoxian.cn/d/1239-apache-struts2
- https://oopsdc.com/post/apache%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://www.rapid7.com/db/modules/exploit/multi/http/struts_include_params/
- https://www.exploit-db.com/exploits/25980
- https://tttang.com/archive/1583/
