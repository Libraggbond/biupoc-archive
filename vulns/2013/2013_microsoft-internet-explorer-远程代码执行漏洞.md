---
title: Microsoft Internet Explorer 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Internet Explorer
published: '2013-09-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hOvWD0HZfURPispF97xdlVhH1ppArOwGuLz3fjAIoetiDxfBET3nMjJBVqGFPS90MrU1RH1Fa5pFSPc_zPo-Zk7PSxCEepriFbVl7i24TQ
references:
- https://www.cnblogs.com/Salvere-Safe/p/15140568.html
- https://www.cup.edu.cn/nic/docs/2025-05/6096656069d046ff9bbba3d58f9bcd65.pdf
- https://blog.csdn.net/Cody_Ren/article/details/103852078
- https://www.h3c.com/cn/d_201602/918325_30003_0.htm
- https://itsc.nju.edu.cn/da/2d/c41947a514605/page.htm
- https://support.microsoft.com/zh-cn/topic/ms17-006-internet-explorer-%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0-2017-%E5%B9%B4-3-%E6%9C%88-14-%E6%97%A5-902c61e5-5c52-1149-3c44-f57b88f1cdfb
- https://it.aqnu.edu.cn/info/1040/3681.htm
- https://www.sentinelone.com/vulnerability-database/cve-2020-1380/
- https://www.anquanke.com/post/id/200170
- https://www.secrss.com/articles/13961
- https://www.qztc.edu.cn/wlzx/2019/0929/c5889a237574/page.htm
- https://www.antiy.com/response/20190925-2.html
- https://digital.nhs.uk/cyber-alerts/2020/cc-3350
- https://nic.hrbeu.edu.cn/info/1004/1564.htm
- https://xxc.snnu.edu.cn/info/1026/2663.htm
- https://xlab.tencent.com/cn/2015/11/30/xlab-15-003/
- https://nvd.nist.gov/vuln/detail/cve-2018-8631
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-093
- https://www.sentinelone.com/vulnerability-database/cve-2020-0674/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2014/ms14-080
---

# Microsoft Internet Explorer 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hOvWD0HZfURPispF97xdlVhH1ppArOwGuLz3fjAIoetiDxfBET3nMjJBVqGFPS90MrU1RH1Fa5pFSPc_zPo-Zk7PSxCEepriFbVl7i24TQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Internet Explorer
- **收录日期**：2013-09-18
- **PoC 状态**：Not yet public

## 描述

Internet Explorer（IE）是美国微软（Microsoft）公司开发的一款Web浏览器，是Windows操作系统附带的默认浏览器。 Microsoft IE 6至11版本中的mshtml.dll文件中的SetMouseCapture功能实现中存在远程代码执行漏洞，该漏洞源于程序访问内存中已被删除或尚未正确分配的对象。攻击者可借助特制的网站并诱使用户查看该网站，利用该漏洞在IE中的当前用户的上下文中执行任意代码，可造成内存损坏。成功利用此漏洞的攻击者可获得与当前用户相同的用户权限。如果当前用户使用管理用户权限登录，成功利用此漏洞的攻击者便可完全控制受影响的系统。攻击者可随后安装程序；查看、更改或删除数据；或者创建拥有完全用户权限的新帐户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/Salvere-Safe/p/15140568.html
- https://www.cup.edu.cn/nic/docs/2025-05/6096656069d046ff9bbba3d58f9bcd65.pdf
- https://blog.csdn.net/Cody_Ren/article/details/103852078
- https://www.h3c.com/cn/d_201602/918325_30003_0.htm
- https://itsc.nju.edu.cn/da/2d/c41947a514605/page.htm
- https://support.microsoft.com/zh-cn/topic/ms17-006-internet-explorer-%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0-2017-%E5%B9%B4-3-%E6%9C%88-14-%E6%97%A5-902c61e5-5c52-1149-3c44-f57b88f1cdfb
- https://it.aqnu.edu.cn/info/1040/3681.htm
- https://www.sentinelone.com/vulnerability-database/cve-2020-1380/
- https://www.anquanke.com/post/id/200170
- https://www.secrss.com/articles/13961
- https://www.qztc.edu.cn/wlzx/2019/0929/c5889a237574/page.htm
- https://www.antiy.com/response/20190925-2.html
- https://digital.nhs.uk/cyber-alerts/2020/cc-3350
- https://nic.hrbeu.edu.cn/info/1004/1564.htm
- https://xxc.snnu.edu.cn/info/1026/2663.htm
- https://xlab.tencent.com/cn/2015/11/30/xlab-15-003/
- https://nvd.nist.gov/vuln/detail/cve-2018-8631
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-093
- https://www.sentinelone.com/vulnerability-database/cve-2020-0674/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2014/ms14-080
