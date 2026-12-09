---
title: php-fpm远程代码执行漏洞
cve: ''
severity: 高危
type: 命令注入
vendor: ''
product: linux_enterprise_software_development_kit
published: '2012-05-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/l5HYMaymkMTIxDLfVBjRLDKAcyMLa9JXoQJInQbGe6cRp47CJaF_BS4WZUoLnSDtnTXAA4DyeaGSAQ
references:
- https://github.com/vulhub/vulhub/blob/master/php/CVE-2019-11043/README.zh-cn.md
- https://www.cnblogs.com/qianfu/p/17530865.html
- https://guokeya.github.io/post/PJEZYOdiL/
- https://bbs.kanxue.com/thread-255248-1.htm
- https://zhuanlan.zhihu.com/p/466743771
- https://cloud.tencent.com/developer/article/2118360
- https://www.svenbeast.com/post/dyp738nRt/
- https://github.com/JnuSimba/MiscSecNotes/blob/master/%E6%BC%8F%E6%B4%9E%E7%A7%91%E6%99%AE/PHP-FPM%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://medium.com/@knownsec404team/php-fpm-remote-code-execution-vulnerability-cve-2019-11043-analysis-35fd605dd2dc
- https://blog.csdn.net/m0_74823434/article/details/145287722
- https://nvd.nist.gov/vuln/detail/cve-2019-11043
- https://www.exploit-db.com/exploits/47553
- https://www.rapid7.com/db/modules/exploit/multi/http/php_fpm_rce/
- https://blog.qualys.com/product-tech/2019/10/30/php-remote-code-execution-vulnerability-cve-2019-11043
- https://github.com/lindemer/CVE-2019-11043
- https://www.f5.com/company/blog/nginx/php-fpm-cve-2019-11043-vulnerability-nginx
---

# php-fpm远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l5HYMaymkMTIxDLfVBjRLDKAcyMLa9JXoQJInQbGe6cRp47CJaF_BS4WZUoLnSDtnTXAA4DyeaGSAQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令注入
- **影响产品**：linux_enterprise_software_development_kit
- **收录日期**：2012-05-11
- **PoC 状态**：Not yet public

## 描述

php-fpm远程代码执行漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/vulhub/vulhub/blob/master/php/CVE-2019-11043/README.zh-cn.md
- https://www.cnblogs.com/qianfu/p/17530865.html
- https://guokeya.github.io/post/PJEZYOdiL/
- https://bbs.kanxue.com/thread-255248-1.htm
- https://zhuanlan.zhihu.com/p/466743771
- https://cloud.tencent.com/developer/article/2118360
- https://www.svenbeast.com/post/dyp738nRt/
- https://github.com/JnuSimba/MiscSecNotes/blob/master/%E6%BC%8F%E6%B4%9E%E7%A7%91%E6%99%AE/PHP-FPM%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://medium.com/@knownsec404team/php-fpm-remote-code-execution-vulnerability-cve-2019-11043-analysis-35fd605dd2dc
- https://blog.csdn.net/m0_74823434/article/details/145287722
- https://nvd.nist.gov/vuln/detail/cve-2019-11043
- https://www.exploit-db.com/exploits/47553
- https://www.rapid7.com/db/modules/exploit/multi/http/php_fpm_rce/
- https://blog.qualys.com/product-tech/2019/10/30/php-remote-code-execution-vulnerability-cve-2019-11043
- https://github.com/lindemer/CVE-2019-11043
- https://www.f5.com/company/blog/nginx/php-fpm-cve-2019-11043-vulnerability-nginx
