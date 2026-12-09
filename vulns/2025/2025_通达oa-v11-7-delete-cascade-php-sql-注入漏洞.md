---
title: 通达OA v11.7 delete_cascade.php SQL 注入漏洞
cve: ''
severity: 高危
type: 两高一弱2025,盲注,SQL注入
vendor: 通达
product: 通达OA
published: '2025-09-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sX5ZbBwU4cH1PMDJL2WqJW4DYKN-KRmr1OwtcqQc3C2p_1CLIGfP-3lb8Tcszis9nahWSX9AQHLaSOzWdghqe8TFML2qoC1FD3OURYM
references:
- https://peiqi.wgpsec.org/wiki/oa/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA%20v11.7%20delete_cascade.php%20%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5.html
- https://www.cnblogs.com/bonelee/p/14700968.html
- https://www.anquanke.com/post/id/234533
- http://www.ol4three.com/2020/09/17/WEB/Exploit/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA-v11-7-%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5/
- https://blog.csdn.net/qq_44657899/article/details/118367966
- https://www.anquanke.com/post/id/218407
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E9%80%9A%E8%BE%BEoa/%E9%80%9A%E8%BE%BEoa%2011.7%20%E5%90%8E%E5%8F%B0sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%26rce/
- https://blog.csdn.net/weixin_44578334/article/details/108937446
---

# 通达OA v11.7 delete_cascade.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sX5ZbBwU4cH1PMDJL2WqJW4DYKN-KRmr1OwtcqQc3C2p_1CLIGfP-3lb8Tcszis9nahWSX9AQHLaSOzWdghqe8TFML2qoC1FD3OURYM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：两高一弱2025,盲注,SQL注入
- **影响产品**：通达OA
- **收录日期**：2025-09-12
- **PoC 状态**：Not yet public

## 描述

通达OA是一款专业的协同办公自动化软件，为企业提供全面的办公管理解决方案。通达OA /general/system/seal_manage/iweboffice/delete_seal.php 接口存在SQL注入漏洞，攻击者可以通过构造恶意SQL语句，未经授权访问数据库，获取敏感信息，篡改数据或破坏数据库的完整性，可能导致企业核心数据泄露或业务中断。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://peiqi.wgpsec.org/wiki/oa/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA%20v11.7%20delete_cascade.php%20%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5.html
- https://www.cnblogs.com/bonelee/p/14700968.html
- https://www.anquanke.com/post/id/234533
- http://www.ol4three.com/2020/09/17/WEB/Exploit/%E9%80%9A%E8%BE%BEOA/%E9%80%9A%E8%BE%BEOA-v11-7-%E5%90%8E%E5%8F%B0SQL%E6%B3%A8%E5%85%A5/
- https://blog.csdn.net/qq_44657899/article/details/118367966
- https://www.anquanke.com/post/id/218407
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E9%80%9A%E8%BE%BEoa/%E9%80%9A%E8%BE%BEoa%2011.7%20%E5%90%8E%E5%8F%B0sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%26rce/
- https://blog.csdn.net/weixin_44578334/article/details/108937446
