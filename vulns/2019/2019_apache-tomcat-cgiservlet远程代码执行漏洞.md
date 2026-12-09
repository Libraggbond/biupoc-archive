---
title: Apache Tomcat CGIServlet远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: apache
product: Apache Tomcat
published: '2019-04-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oYkU8jH6bzz1R8v_6qe32wVKaO8gQvkmpVmZVPZDAD4yoUc_NvIHFKd36iuEBZvPuHikb7ZZ2slGDoRBdlzx5QyoIeyiUWkO85YF
references:
- https://nvd.nist.gov/vuln/detail/CVE-2019-0232
- https://www.cnblogs.com/liliyuanshangcao/p/10731966.html
- https://zhuanlan.zhihu.com/p/66906576
- https://blog.lyle.ac.cn/2019/04/20/cve-2019-0232/
- https://blog.nsfocus.net/cve-2019-0232/
- https://www.sqyysec.com/Apache-Tomcat-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%EF%BC%88CVE-2019-0232%EF%BC%89/
- https://www.ksyun.com/cms/notice/104.html
- https://avd.aliyun.com/detail?id=AVD-2019-0232
- https://www.exploit-db.com/exploits/47073
- https://wwws.nightwatchcybersecurity.com/2019/04/30/remote-code-execution-rce-in-cgi-servlet-apache-tomcat-on-windows-cve-2019-0232/
- https://github.com/jas502n/CVE-2019-0232
- https://www.trendmicro.com/en_us/research/19/d/uncovering-cve-2019-0232-a-remote-code-execution-vulnerability-in-apache-tomcat.html
- https://github.com/setrus/CVE-2019-0232
---

# Apache Tomcat CGIServlet远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oYkU8jH6bzz1R8v_6qe32wVKaO8gQvkmpVmZVPZDAD4yoUc_NvIHFKd36iuEBZvPuHikb7ZZ2slGDoRBdlzx5QyoIeyiUWkO85YF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Apache Tomcat
- **收录日期**：2019-04-15
- **PoC 状态**：Not yet public

## 描述

在启用了enableCmdLineArguments的Windows上运行时，Apache Tomcat 9.0.0.M1到9.0.17,8.5.0到8.5.39和7.0.0到7.0.93中的CGI Servlet很容易受到远程执行代码的影响JRE将命令行参数传递给Windows的方式。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2019-0232
- https://www.cnblogs.com/liliyuanshangcao/p/10731966.html
- https://zhuanlan.zhihu.com/p/66906576
- https://blog.lyle.ac.cn/2019/04/20/cve-2019-0232/
- https://blog.nsfocus.net/cve-2019-0232/
- https://www.sqyysec.com/Apache-Tomcat-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%EF%BC%88CVE-2019-0232%EF%BC%89/
- https://www.ksyun.com/cms/notice/104.html
- https://avd.aliyun.com/detail?id=AVD-2019-0232
- https://www.exploit-db.com/exploits/47073
- https://wwws.nightwatchcybersecurity.com/2019/04/30/remote-code-execution-rce-in-cgi-servlet-apache-tomcat-on-windows-cve-2019-0232/
- https://github.com/jas502n/CVE-2019-0232
- https://www.trendmicro.com/en_us/research/19/d/uncovering-cve-2019-0232-a-remote-code-execution-vulnerability-in-apache-tomcat.html
- https://github.com/setrus/CVE-2019-0232
