---
title: Apache Struts 代码注入漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: apache
product: Apache Struts
published: '2020-12-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vI720mPPQV_52Sg3rWgR6FZ6HDMjheTFay8fMGnQFHPNtIrg2dn7SMAOL_Ury1juo89RL1G4Xps0x60
references:
- https://www.secrss.com/articles/86949
- https://it.ruc.edu.cn/wlaq/6a6b752e54c04534a8c1c5592acf56b2.htm
- https://www.cnblogs.com/hgschool/p/17035322.html
- https://cve.imfht.com/product/Apache%20Struts
- https://cloud.tencent.com/developer/article/2624364
- https://nic.imu.edu.cn/info/1095/1919.htm
- https://xxzx.gzhmu.edu.cn/info/1080/2063.htm
- https://avd.aliyun.com/detail?id=AVD-2013-1965
- https://drunkmars.top/2021/08/20/struts2/
- https://www.javasec.org/java-vuls/Struts/Struts2-5.html
- https://www.herodevs.com/blog-posts/apache-struts-vulnerabilities-in-2026-critical-cves-still-unpatched
- https://www.endorlabs.com/learn/remote-code-execution-vulnerabilities-in-apache-struts
- https://blog.qualys.com/vulnerabilities-threat-research/2021/09/21/apache-struts-2-double-ognl-evaluation-vulnerability-cve-2020-17530
- https://www.blackduck.com/blog/cve-2017-5638-apache-struts-vulnerability-explained.html
- https://www.acunetix.com/vulnerabilities/web/apache-struts2-remote-code-execution-vulnerability/
---

# Apache Struts 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vI720mPPQV_52Sg3rWgR6FZ6HDMjheTFay8fMGnQFHPNtIrg2dn7SMAOL_Ury1juo89RL1G4Xps0x60) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Apache Struts
- **收录日期**：2020-12-11
- **PoC 状态**：Not yet public

## 描述

Apache Struts是美国阿帕奇（Apache）基金会的一个开源项目，是一套用于创建企业级Java Web应用的开源MVC框架，主要提供两个版本框架产品，Struts 1和Struts 2。 Struts 存在代码注入漏洞，攻击者可利用该漏洞可以通过强迫Struts的OGNL评估来使用漏洞来运行代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secrss.com/articles/86949
- https://it.ruc.edu.cn/wlaq/6a6b752e54c04534a8c1c5592acf56b2.htm
- https://www.cnblogs.com/hgschool/p/17035322.html
- https://cve.imfht.com/product/Apache%20Struts
- https://cloud.tencent.com/developer/article/2624364
- https://nic.imu.edu.cn/info/1095/1919.htm
- https://xxzx.gzhmu.edu.cn/info/1080/2063.htm
- https://avd.aliyun.com/detail?id=AVD-2013-1965
- https://drunkmars.top/2021/08/20/struts2/
- https://www.javasec.org/java-vuls/Struts/Struts2-5.html
- https://www.herodevs.com/blog-posts/apache-struts-vulnerabilities-in-2026-critical-cves-still-unpatched
- https://www.endorlabs.com/learn/remote-code-execution-vulnerabilities-in-apache-struts
- https://blog.qualys.com/vulnerabilities-threat-research/2021/09/21/apache-struts-2-double-ognl-evaluation-vulnerability-cve-2020-17530
- https://www.blackduck.com/blog/cve-2017-5638-apache-struts-vulnerability-explained.html
- https://www.acunetix.com/vulnerabilities/web/apache-struts2-remote-code-execution-vulnerability/
