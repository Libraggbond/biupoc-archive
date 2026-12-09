---
title: Microsoft Internet Explorer Link属性远程代码执行漏洞
cve: ''
severity: 严重
type: 缓冲区溢出
vendor: microsoft
product: Microsoft Internet Explorer
published: '2011-06-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FgDxy9k4-vyGL5T4qOmOBQvmYkRolHk_67zQDRLYrNH9-nhk0Yc6JiQRbQ7Ck7tAVqyHqdUOnlRSt_Q8UQlXNnDKIVyW09w4iVLWgKZR6JZiaSqVfyhKcPk
references:
- https://cve.imfht.com/detail/CVE-2011-1250
- https://www.cnblogs.com/Salvere-Safe/p/15140568.html
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2012/ms12-023
- https://xxb.fudan.edu.cn/43/be/c33375a410558/page.htm
- https://www.51cto.com/article/180237.html
- https://www.anquanke.com/post/id/85568
- https://sxxdckj.com/cms/a/Internet-Explorer-yuan-cheng-dai-ma-zhi-xing-lou-dong.html
- https://www.cnblogs.com/tsimfeiwan/p/11993640.html
- https://www.h3c.com/cn/d_201602/918325_30003_0.htm
- https://xlab.tencent.com/cn/2015/12/29/xlab-15-025/
- https://it.aqnu.edu.cn/info/1040/3681.htm
- https://xxwl.ncu.edu.cn/info/1005/4209.htm
- https://nic.hrbeu.edu.cn/info/1004/1564.htm
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=3900
- https://www.sentinelone.com/vulnerability-database/cve-2020-0674/
- https://nvd.nist.gov/vuln/detail/cve-2018-8631
---

# Microsoft Internet Explorer Link属性远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FgDxy9k4-vyGL5T4qOmOBQvmYkRolHk_67zQDRLYrNH9-nhk0Yc6JiQRbQ7Ck7tAVqyHqdUOnlRSt_Q8UQlXNnDKIVyW09w4iVLWgKZR6JZiaSqVfyhKcPk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：缓冲区溢出
- **影响产品**：Microsoft Internet Explorer
- **收录日期**：2011-06-17
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet Explorer是美国微软（Microsoft）公司发布的Windows操作系统中默认捆绑的Web浏览器。 Microsoft Internet Explorer 6至9版本在处理畸形的Link对象属性操作时会触发非预期的对象访问，导致非法访问内存，可能最终引发IE进程崩溃或执行任意指令。远程攻击者可通过诱使用户访问包含恶意内容的网页在用户系统上执行任意代码，从而控制用户系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2011-1250
- https://www.cnblogs.com/Salvere-Safe/p/15140568.html
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2012/ms12-023
- https://xxb.fudan.edu.cn/43/be/c33375a410558/page.htm
- https://www.51cto.com/article/180237.html
- https://www.anquanke.com/post/id/85568
- https://sxxdckj.com/cms/a/Internet-Explorer-yuan-cheng-dai-ma-zhi-xing-lou-dong.html
- https://www.cnblogs.com/tsimfeiwan/p/11993640.html
- https://www.h3c.com/cn/d_201602/918325_30003_0.htm
- https://xlab.tencent.com/cn/2015/12/29/xlab-15-025/
- https://it.aqnu.edu.cn/info/1040/3681.htm
- https://xxwl.ncu.edu.cn/info/1005/4209.htm
- https://nic.hrbeu.edu.cn/info/1004/1564.htm
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=3900
- https://www.sentinelone.com/vulnerability-database/cve-2020-0674/
- https://nvd.nist.gov/vuln/detail/cve-2018-8631
