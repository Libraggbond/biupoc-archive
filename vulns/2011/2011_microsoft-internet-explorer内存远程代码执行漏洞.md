---
title: Microsoft Internet Explorer内存远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Internet Explorer
published: '2011-02-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eyjyQQZ4wITe05ltzXJcGVn7Q6b9vz8sE5zkcKSyJ9K1BGcBoRDk6jAt_JGY57uITHQ9L-H2WQW8RTXtZBa74XMvswabFvhsM1t1q55wIFoJ6adS
references:
- https://www.cnblogs.com/Salvere-Safe/p/15140568.html
- https://itsc.nju.edu.cn/da/2d/c41947a514605/page.htm
- https://www1.szu.edu.cn/nc/view.asp?id=450
- https://www.secrss.com/articles/17750
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2015/ms15-056
- https://it.aqnu.edu.cn/info/1040/3681.htm
- https://avd.aliyun.com/detail?id=AVD-2019-1236
- https://www.anquanke.com/post/id/162324
- https://www.antiy.com/response/20190925-2.html
- https://nvd.nist.gov/vuln/detail/cve-2018-8631
- https://www.sentinelone.com/vulnerability-database/cve-2020-0674/
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2019-1367
- https://nvd.nist.gov/vuln/detail/cve-2020-0674
---

# Microsoft Internet Explorer内存远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eyjyQQZ4wITe05ltzXJcGVn7Q6b9vz8sE5zkcKSyJ9K1BGcBoRDk6jAt_JGY57uITHQ9L-H2WQW8RTXtZBa74XMvswabFvhsM1t1q55wIFoJ6adS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Internet Explorer
- **收录日期**：2011-02-11
- **PoC 状态**：Not yet public

## 描述

Internet Explorer是Windows操作系统中默认捆绑的WEB浏览器。 IE在处理畸形的CSS文件引用及对象事件时存在内存破坏漏洞，远程攻击者可能利用此漏洞通过诱使用户访问恶意网页而获取与当前用户相同的权限。如果用户以管理员身份登录，攻击者可利用此漏洞完全控制受影响系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/Salvere-Safe/p/15140568.html
- https://itsc.nju.edu.cn/da/2d/c41947a514605/page.htm
- https://www1.szu.edu.cn/nc/view.asp?id=450
- https://www.secrss.com/articles/17750
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2015/ms15-056
- https://it.aqnu.edu.cn/info/1040/3681.htm
- https://avd.aliyun.com/detail?id=AVD-2019-1236
- https://www.anquanke.com/post/id/162324
- https://www.antiy.com/response/20190925-2.html
- https://nvd.nist.gov/vuln/detail/cve-2018-8631
- https://www.sentinelone.com/vulnerability-database/cve-2020-0674/
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2019-1367
- https://nvd.nist.gov/vuln/detail/cve-2020-0674
