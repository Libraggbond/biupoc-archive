---
title: Microsoft Internet Explorer InjectHTMLStream 释放后使用远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Internet Explorer
published: '2012-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cxhUoua4IX5lwEvu0xtrrgbvdcr3ZvIXJ8BZnEkTOo876gTqsOwj9X5BgZa73Q9FCjKjUI7LW3ONLUOEkfZZiSgPA7oOa88868sDeKd8HXNOUEIXpr9EtYA9Y_h8njar1NClEEF_ATEyU3nGuZZ6
references:
- https://www.cvedetails.com/cve/CVE-2012-4781/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2012/ms12-077
- https://nvd.nist.gov/vuln/detail/CVE-2012-4781
- https://www.cert-in.org.in/s2cMainServlet?pageid=PUBVLNOTES01&VLCODE=CIVN-2012-0113
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2012/ms12-077
- https://www.nsfocus.net/vulndb/21750
- https://www.sonicwall.com/blog/microsoft-security-bulletin-coverage-dec-11-2012
- https://cve.imfht.com/detail/CVE-2012-4781?lang=en
---

# Microsoft Internet Explorer InjectHTMLStream 释放后使用远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cxhUoua4IX5lwEvu0xtrrgbvdcr3ZvIXJ8BZnEkTOo876gTqsOwj9X5BgZa73Q9FCjKjUI7LW3ONLUOEkfZZiSgPA7oOa88868sDeKd8HXNOUEIXpr9EtYA9Y_h8njar1NClEEF_ATEyU3nGuZZ6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Internet Explorer
- **收录日期**：2012-12-12
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet Explorer是美国微软（Microsoft）公司发布的Windows操作系统中默认捆绑的Web浏览器。 Microsoft Internet Explorer 6至10版本中存在释放后使用漏洞。通过特制的网站触发对已删除的对象的访问，远程攻击者利用该漏洞执行任意代码，又名‘InjectHTMLStream释放后使用漏洞’。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cvedetails.com/cve/CVE-2012-4781/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2012/ms12-077
- https://nvd.nist.gov/vuln/detail/CVE-2012-4781
- https://www.cert-in.org.in/s2cMainServlet?pageid=PUBVLNOTES01&VLCODE=CIVN-2012-0113
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2012/ms12-077
- https://www.nsfocus.net/vulndb/21750
- https://www.sonicwall.com/blog/microsoft-security-bulletin-coverage-dec-11-2012
- https://cve.imfht.com/detail/CVE-2012-4781?lang=en
