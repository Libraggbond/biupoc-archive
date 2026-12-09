---
title: Apache Solr /select 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: apache
product: Apache Solr
published: '2023-09-13 16:50:07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NtRXpIgHpoD2yF7qUH2TJJA9YwEZST0vN6tIcPkrbinjVr5rbvfRPKmTmCeib5tvi-THd--ux0tenH-aL1vhwhcCNPuXHac
references:
- https://github.com/FunctFan/gewuzz-security/blob/master/lou-dong-wa-jue-1/lou-dong-fu-xian/web-fu-wu-zu-jian/apache-solr-yuan-cheng-ming-ling-zhi-hang-lou-dong-cve20190193.md
- https://www.cnblogs.com/it-sec/p/18574572
- https://www.geekby.site/2019/08/apache-solr-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://zhuanlan.zhihu.com/p/89820832
- https://cloud.tencent.com/developer/article/1541594
- https://blog.csdn.net/qq_62717550/article/details/144000713
- https://juejin.cn/post/7149048619297931272
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Apache%20Solr/Apache%20Solr%20Velocity%E6%A8%A1%E7%89%88%E6%B3%A8%E5%85%A5%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C/
- https://superxiaoxiong.github.io/2017/10/27/Apache-Solr-XML%E5%A4%96%E9%83%A8%E5%AE%9E%E4%BD%93%E6%89%A9%E5%B1%95%E5%92%8C%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(CVE-2017-12629)%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://zhuanlan.zhihu.com/p/775563172
- https://kylingit.com/blog/cve-2019-0193-apache-solr%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://www.geekby.site/2020/01/apache-solr%E6%A8%A1%E6%9D%BF%E6%B3%A8%E5%85%A5%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-Solr-Velocity-%E6%B3%A8%E5%85%A5%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2019-17558.md
- https://cn-sec.com/archives/1124879.html
- https://www.saury.net/216.html
- https://rivers.chaitin.cn/blog/cqcthuh0lnee0vjd58o0
- https://cloud.tencent.com/developer/article/1532753
- https://www.cnblogs.com/ggc-gyx/p/CVE-2019-17558.html
- https://zhuanlan.zhihu.com/p/661666611
- https://www.tenable.com/blog/cve-2019-17558-apache-solr-vulnerable-to-remote-code-execution-zero-day-vulnerability
- https://www.exploit-db.com/exploits/47572
- https://nsfocusglobal.com/apache-solr-remote-code-execution-vulnerability-cve-2019-0193-threat-alert/
- https://github.com/vulhub/vulhub/blob/master/solr/CVE-2019-0193/README.md
---

# Apache Solr /select 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NtRXpIgHpoD2yF7qUH2TJJA9YwEZST0vN6tIcPkrbinjVr5rbvfRPKmTmCeib5tvi-THd--ux0tenH-aL1vhwhcCNPuXHac) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Apache Solr
- **收录日期**：2023-09-13 16:50:07
- **PoC 状态**：Not yet public

## 描述

Apache Solr /select 远程命令执行漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/FunctFan/gewuzz-security/blob/master/lou-dong-wa-jue-1/lou-dong-fu-xian/web-fu-wu-zu-jian/apache-solr-yuan-cheng-ming-ling-zhi-hang-lou-dong-cve20190193.md
- https://www.cnblogs.com/it-sec/p/18574572
- https://www.geekby.site/2019/08/apache-solr-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://zhuanlan.zhihu.com/p/89820832
- https://cloud.tencent.com/developer/article/1541594
- https://blog.csdn.net/qq_62717550/article/details/144000713
- https://juejin.cn/post/7149048619297931272
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Apache%20Solr/Apache%20Solr%20Velocity%E6%A8%A1%E7%89%88%E6%B3%A8%E5%85%A5%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C/
- https://superxiaoxiong.github.io/2017/10/27/Apache-Solr-XML%E5%A4%96%E9%83%A8%E5%AE%9E%E4%BD%93%E6%89%A9%E5%B1%95%E5%92%8C%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(CVE-2017-12629)%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://zhuanlan.zhihu.com/p/775563172
- https://kylingit.com/blog/cve-2019-0193-apache-solr%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://www.geekby.site/2020/01/apache-solr%E6%A8%A1%E6%9D%BF%E6%B3%A8%E5%85%A5%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/middleware/Apache-Solr-Velocity-%E6%B3%A8%E5%85%A5%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2019-17558.md
- https://cn-sec.com/archives/1124879.html
- https://www.saury.net/216.html
- https://rivers.chaitin.cn/blog/cqcthuh0lnee0vjd58o0
- https://cloud.tencent.com/developer/article/1532753
- https://www.cnblogs.com/ggc-gyx/p/CVE-2019-17558.html
- https://zhuanlan.zhihu.com/p/661666611
- https://www.tenable.com/blog/cve-2019-17558-apache-solr-vulnerable-to-remote-code-execution-zero-day-vulnerability
- https://www.exploit-db.com/exploits/47572
- https://nsfocusglobal.com/apache-solr-remote-code-execution-vulnerability-cve-2019-0193-threat-alert/
- https://github.com/vulhub/vulhub/blob/master/solr/CVE-2019-0193/README.md
