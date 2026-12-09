---
title: Apache Struts 任意OGNL代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: apache
product: Apache Struts
published: '2013-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eQ0WXxMzO9UCYupOkzNzeJmvWPW7S_kcpuV3sBidgPk7Uvx1NUkbi5KWDt8whybNLQhr8JB90XdSxS_IKGLOzVYp3RSb
references:
- https://www.4hou.com/posts/VlRB
- https://www.cnblogs.com/17bdw/p/10569117.html
- https://rivers.chaitin.cn/blog/cq94l4h0lnechd243l00
- https://www.ch35tnut.com/zh-cn/vulnerability/cve-2020-17530-apache-struts-ognl-rce/
- https://developer.aliyun.com/article/1160444
- https://cloud.tencent.com/developer/article/2667927
- https://cryin.github.io/blog/struts2-vulnerability-analysis-and-OGNL-research/
- https://www.anquanke.com/post/id/246100
- https://nosec.org/m/share/2354.html
- https://oopsdc.com/post/apache%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://blog.csdn.net/qq_68163788/article/details/139815491
- https://drunkmars.top/2021/08/20/struts2/
- https://qkl.seebug.org/vuldb/ssvid-60836
- https://www.wanganke.com/web/article/show/3746
- https://www.liuhaihua.cn/archives/562713.html
- https://zhuanlan.zhihu.com/p/722144949
- https://su18.org/post/struts2-2/
- https://www.secrss.com/articles/24780
- https://blog.qualys.com/vulnerabilities-threat-research/2021/09/21/apache-struts-2-double-ognl-evaluation-vulnerability-cve-2020-17530
- https://nvd.nist.gov/vuln/detail/CVE-2019-0230
---

# Apache Struts 任意OGNL代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eQ0WXxMzO9UCYupOkzNzeJmvWPW7S_kcpuV3sBidgPk7Uvx1NUkbi5KWDt8whybNLQhr8JB90XdSxS_IKGLOzVYp3RSb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Apache Struts
- **收录日期**：2013-07-17
- **PoC 状态**：Not yet public

## 描述

Apache Struts是美国阿帕奇（Apache）软件基金会负责维护的一个开源项目，是一套用于创建企业级Java Web应用的开源MVC框架，主要提供两个版本框架产品，Struts 1和Struts 2。 Apache Struts 2.0.0至2.3.14.2版本中存在远程命令执行漏洞。远程攻击者可借助在通配符匹配期间不正确处理的操作名称的请求，利用该漏洞执行任意OGNL代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.4hou.com/posts/VlRB
- https://www.cnblogs.com/17bdw/p/10569117.html
- https://rivers.chaitin.cn/blog/cq94l4h0lnechd243l00
- https://www.ch35tnut.com/zh-cn/vulnerability/cve-2020-17530-apache-struts-ognl-rce/
- https://developer.aliyun.com/article/1160444
- https://cloud.tencent.com/developer/article/2667927
- https://cryin.github.io/blog/struts2-vulnerability-analysis-and-OGNL-research/
- https://www.anquanke.com/post/id/246100
- https://nosec.org/m/share/2354.html
- https://oopsdc.com/post/apache%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://blog.csdn.net/qq_68163788/article/details/139815491
- https://drunkmars.top/2021/08/20/struts2/
- https://qkl.seebug.org/vuldb/ssvid-60836
- https://www.wanganke.com/web/article/show/3746
- https://www.liuhaihua.cn/archives/562713.html
- https://zhuanlan.zhihu.com/p/722144949
- https://su18.org/post/struts2-2/
- https://www.secrss.com/articles/24780
- https://blog.qualys.com/vulnerabilities-threat-research/2021/09/21/apache-struts-2-double-ognl-evaluation-vulnerability-cve-2020-17530
- https://nvd.nist.gov/vuln/detail/CVE-2019-0230
