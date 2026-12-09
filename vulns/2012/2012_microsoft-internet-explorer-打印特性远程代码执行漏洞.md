---
title: Microsoft Internet Explorer 打印特性远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Internet Explorer
published: '2012-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r22MFZ3IJencrO7ZkgQ-kt4N7YG1670uMUpqoGBgoSqU94vVW0y0TZXgYvt8kzi6iOQaYPkjePCs0V-mf06RJLfvzIZJcNlAhsV-qjqFhU2uM9pOkxUug8jZCA
references:
- https://cve.imfht.com/detail/CVE-2012-0168
- https://www.cup.edu.cn/nic/docs/2025-05/6096656069d046ff9bbba3d58f9bcd65.pdf
- https://www.cnblogs.com/Salvere-Safe/p/15140568.html
- https://www.h3c.com/cn/d_201602/918325_30003_0.htm
- https://blog.csdn.net/Cody_Ren/article/details/103852078
- https://it.aqnu.edu.cn/info/1040/3681.htm
- https://xlab.tencent.com/cn/2015/12/29/xlab-15-025/
- https://www.secrss.com/articles/13961
- https://bbs.huaweicloud.com/blogs/120081
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2016/ms16-001
- https://xxc.snnu.edu.cn/info/1026/2663.htm
- https://www.netentsec.com/support/show-loopholeupgrade-963.html
- https://bbs.huaweicloud.com/blogs/152359
- https://www.corp-email.com/775.html
- https://qkl.seebug.org/vuldb/ssvid-60700
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=3900
- https://www.anquanke.com/post/id/266935
- https://nic.gzist.edu.cn/page.jsp?urltype=news.NewsContentUrl&wbtreeid=2132&wbnewsid=1801
- https://support.catonetworks.com/hc/zh-cn/articles/4403558273169-CVE-2021-1675-%E5%92%8C-CVE-2021-34527-PrintNightmare-Windows-%E6%89%93%E5%8D%B0%E5%90%8E%E5%8F%B0%E5%A4%84%E7%90%86%E7%A8%8B%E5%BA%8F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C
- https://www.antiy.com/response/20190925-2.html
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-093
- https://nvd.nist.gov/vuln/detail/cve-2018-8631
- https://www.sentinelone.com/vulnerability-database/cve-2020-0674/
---

# Microsoft Internet Explorer 打印特性远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r22MFZ3IJencrO7ZkgQ-kt4N7YG1670uMUpqoGBgoSqU94vVW0y0TZXgYvt8kzi6iOQaYPkjePCs0V-mf06RJLfvzIZJcNlAhsV-qjqFhU2uM9pOkxUug8jZCA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Internet Explorer
- **收录日期**：2012-04-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet Explorer是美国微软（Microsoft）公司发布的Windows操作系统中默认捆绑的Web浏览器。 Microsoft Internet Explorer 6至9版本中存在漏洞。远程攻击者可利用该漏洞借助在“链接打印列表”打印操作中未正确处理的特制HTML文档，执行任意代码。也称“打印特性远程代码执行漏洞”。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2012-0168
- https://www.cup.edu.cn/nic/docs/2025-05/6096656069d046ff9bbba3d58f9bcd65.pdf
- https://www.cnblogs.com/Salvere-Safe/p/15140568.html
- https://www.h3c.com/cn/d_201602/918325_30003_0.htm
- https://blog.csdn.net/Cody_Ren/article/details/103852078
- https://it.aqnu.edu.cn/info/1040/3681.htm
- https://xlab.tencent.com/cn/2015/12/29/xlab-15-025/
- https://www.secrss.com/articles/13961
- https://bbs.huaweicloud.com/blogs/120081
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2016/ms16-001
- https://xxc.snnu.edu.cn/info/1026/2663.htm
- https://www.netentsec.com/support/show-loopholeupgrade-963.html
- https://bbs.huaweicloud.com/blogs/152359
- https://www.corp-email.com/775.html
- https://qkl.seebug.org/vuldb/ssvid-60700
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=3900
- https://www.anquanke.com/post/id/266935
- https://nic.gzist.edu.cn/page.jsp?urltype=news.NewsContentUrl&wbtreeid=2132&wbnewsid=1801
- https://support.catonetworks.com/hc/zh-cn/articles/4403558273169-CVE-2021-1675-%E5%92%8C-CVE-2021-34527-PrintNightmare-Windows-%E6%89%93%E5%8D%B0%E5%90%8E%E5%8F%B0%E5%A4%84%E7%90%86%E7%A8%8B%E5%BA%8F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C
- https://www.antiy.com/response/20190925-2.html
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-093
- https://nvd.nist.gov/vuln/detail/cve-2018-8631
- https://www.sentinelone.com/vulnerability-database/cve-2020-0674/
