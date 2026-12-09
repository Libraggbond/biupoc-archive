---
title: Jeect-boot FreeMarker 远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: Jeect-boot FreeMarker
published: '2024-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pQLWStD9zAvnIkhrhEdB0kgcAekGIgzUb_0trTCnxPLAlIRcuaK-53h2V6-oaauOz8OjCPZ1IPCVUE9BAm2Ll_LTw6Pi-ztbzA
references:
- https://www.cnblogs.com/pursue-security/p/17665454.html
- https://stack.chaitin.com/techblog/detail/208
- https://blog.csdn.net/xiayu729100940/article/details/136847745
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/JeecgBoot-SSTI-CVE-2023-4450.md
- https://blog.certcube.com/jeecgboot-jimureport-ssti-rce-cve-2023-4450/
- https://zhuanlan.zhihu.com/p/1888282077968958078
- https://qkl.seebug.org/vuldb/ssvid-99746
- https://c0olw.github.io/2023/08/15/JeecgBoot-SSTI%E4%BB%A5%E5%8F%8AJDBC-RCE/
- https://cloud.tencent.com/developer/news/1159838
- https://juejin.cn/post/7267434484504739892
- https://nic.xaut.edu.cn/info/11846/332381.htm
- https://zhi.oscs1024.com/4711.html
- https://xie.infoq.cn/article/6774540f34bcc89e7e482a246
- https://whoopsunix.com/docs/java/named%20module/
- https://www.ctfiot.com/157621.html
- https://rivers.chaitin.cn/blog/cq70jnqp1rhtmlvvdp0g
- https://blog.csdn.net/qq_45240382/article/details/140508539
- https://comate.baidu.com/zh/page/ec8rk54s6yz
- https://blog.csdn.net/lll78/article/details/155589774
- https://dev.rivers.ctopt.cn/s?keywords=%E9%9D%B6%E5%9C%BA
---

# Jeect-boot FreeMarker 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pQLWStD9zAvnIkhrhEdB0kgcAekGIgzUb_0trTCnxPLAlIRcuaK-53h2V6-oaauOz8OjCPZ1IPCVUE9BAm2Ll_LTw6Pi-ztbzA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Jeect-boot FreeMarker
- **收录日期**：2024-08-01
- **PoC 状态**：Not yet public

## 描述

Jeect-boot FreeMarker存在远程代码执行漏洞。此漏洞是由于对sql参数缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17665454.html
- https://stack.chaitin.com/techblog/detail/208
- https://blog.csdn.net/xiayu729100940/article/details/136847745
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/JeecgBoot-SSTI-CVE-2023-4450.md
- https://blog.certcube.com/jeecgboot-jimureport-ssti-rce-cve-2023-4450/
- https://zhuanlan.zhihu.com/p/1888282077968958078
- https://qkl.seebug.org/vuldb/ssvid-99746
- https://c0olw.github.io/2023/08/15/JeecgBoot-SSTI%E4%BB%A5%E5%8F%8AJDBC-RCE/
- https://cloud.tencent.com/developer/news/1159838
- https://juejin.cn/post/7267434484504739892
- https://nic.xaut.edu.cn/info/11846/332381.htm
- https://zhi.oscs1024.com/4711.html
- https://xie.infoq.cn/article/6774540f34bcc89e7e482a246
- https://whoopsunix.com/docs/java/named%20module/
- https://www.ctfiot.com/157621.html
- https://rivers.chaitin.cn/blog/cq70jnqp1rhtmlvvdp0g
- https://blog.csdn.net/qq_45240382/article/details/140508539
- https://comate.baidu.com/zh/page/ec8rk54s6yz
- https://blog.csdn.net/lll78/article/details/155589774
- https://dev.rivers.ctopt.cn/s?keywords=%E9%9D%B6%E5%9C%BA
