---
title: PHP-FPM 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: php
product: PHP
published: '2012-05-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yczkH0J_myU4ZG8168JGQy4ybA8Vef1bp_sLXmRLVr6MIF87ZP8rU2AtMCoSP3yp555pFlueXpxcJZM
references:
- https://github.com/vulhub/vulhub/blob/master/php/CVE-2019-11043/README.zh-cn.md
- https://www.cnblogs.com/qianfu/p/17530865.html
- https://guokeya.github.io/post/PJEZYOdiL/
- https://zhuanlan.zhihu.com/p/466743771
- https://cloud.tencent.com/developer/article/2118360
- https://blog.csdn.net/m0_74823434/article/details/145287722
- https://github.com/JnuSimba/MiscSecNotes/blob/master/%E6%BC%8F%E6%B4%9E%E7%A7%91%E6%99%AE/PHP-FPM%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://medium.com/@knownsec404team/php-fpm-remote-code-execution-vulnerability-cve-2019-11043-analysis-35fd605dd2dc
- https://nvd.nist.gov/vuln/detail/CVE-2019-11043
- https://www.exploit-db.com/exploits/47553
- https://blog.qualys.com/product-tech/2019/10/30/php-remote-code-execution-vulnerability-cve-2019-11043
- https://www.f5.com/company/blog/nginx/php-fpm-cve-2019-11043-vulnerability-nginx
- https://bugs.php.net/bug.php?id=78599
- https://github.com/neex/phuip-fpizdam
---

# PHP-FPM 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yczkH0J_myU4ZG8168JGQy4ybA8Vef1bp_sLXmRLVr6MIF87ZP8rU2AtMCoSP3yp555pFlueXpxcJZM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2012-05-11
- **PoC 状态**：Not yet public

## 描述

PHP是一种在服务器端执行的嵌入HTML文档的脚本语言。基于PHP-CGI的设置在解析PHP文件查询字符串参数时存在一个漏洞，允许远程攻击者可以利用漏洞执行任意代码。当使用PHP-CGI设置时(如Apache mod_cgid模块)，php-cgi接收查询字符串作为命令行参数，这些参数允许命令行开关如-s, -d或-c传递给php-cgi进程，可被利用泄露源代码或执行任意代码。如-s命令，允许攻击者获取index.php的源代码：http://localhost/index.php?-s其中Apache mod_php和nginx php-fpm不受此漏洞影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/vulhub/vulhub/blob/master/php/CVE-2019-11043/README.zh-cn.md
- https://www.cnblogs.com/qianfu/p/17530865.html
- https://guokeya.github.io/post/PJEZYOdiL/
- https://zhuanlan.zhihu.com/p/466743771
- https://cloud.tencent.com/developer/article/2118360
- https://blog.csdn.net/m0_74823434/article/details/145287722
- https://github.com/JnuSimba/MiscSecNotes/blob/master/%E6%BC%8F%E6%B4%9E%E7%A7%91%E6%99%AE/PHP-FPM%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://medium.com/@knownsec404team/php-fpm-remote-code-execution-vulnerability-cve-2019-11043-analysis-35fd605dd2dc
- https://nvd.nist.gov/vuln/detail/CVE-2019-11043
- https://www.exploit-db.com/exploits/47553
- https://blog.qualys.com/product-tech/2019/10/30/php-remote-code-execution-vulnerability-cve-2019-11043
- https://www.f5.com/company/blog/nginx/php-fpm-cve-2019-11043-vulnerability-nginx
- https://bugs.php.net/bug.php?id=78599
- https://github.com/neex/phuip-fpizdam
