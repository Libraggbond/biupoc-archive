---
title: Redis 主从复制命令执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: redis
product: Redis
published: '2023-09-11 15:38:59'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oJLs7CDN7X-P1sa-IKwRc2CMqblVIHgs3mjYG9vuryjx2tnpJ_kuMdMAlVUXSG8D4A0y2cz7hykJxLWWEZNe
references:
- https://github.com/luckyfuture0177/VULOnceMore/blob/main/%E4%B8%AD%E9%97%B4%E4%BB%B6/Redis%E6%9C%AA%E6%8E%88%E6%9D%83%E4%B8%BB%E4%BB%8E%E5%A4%8D%E5%88%B6RCE.md
- https://zhuanlan.zhihu.com/p/1942229473723413538
- https://www.cnblogs.com/xiaozi/p/13089906.html
- https://www.anquanke.com/post/id/234770
- https://comate.baidu.com/zh/page/q9wy2a2iu69
- https://c0okb.github.io/2020/05/03/Redis%E6%BC%8F%E6%B4%9E%E5%88%A9%E7%94%A8/
- https://developer.aliyun.com/article/1226906
- https://www.geekby.site/2019/07/redis%E5%9F%BA%E4%BA%8E%E4%B8%BB%E4%BB%8E%E5%A4%8D%E5%88%B6%E7%9A%84rce%E5%88%A9%E7%94%A8%E6%96%B9%E5%BC%8F/
- https://www.testzero-wz.com/2019/12/02/Redis%E6%9C%AA%E6%8E%88%E6%9D%83%E4%B8%BB%E4%BB%8E%E5%A4%8D%E5%88%B6%E5%8E%9F%E7%90%86%E8%A7%A3%E6%9E%90%E4%B8%8E%E5%AE%9E%E8%B7%B5/
- https://zone.ci/aliyun/ali_highrisk/11697.html
- https://www.pa55w0rd.online/redis/
- https://blog.csdn.net/alankuo/article/details/142737158
- https://www.cnblogs.com/kalixcn/p/18201935
- https://cloud.tencent.com/developer/article/1646400
- https://zhuanlan.zhihu.com/p/113116872
- https://www.rapid7.com/db/modules/exploit/linux/redis/redis_replication_cmd_exec/
- https://medium.com/@knownsec404team/rce-exploits-of-redis-based-on-master-slave-replication-ef7a664ce1d0
- https://www.exploit-db.com/exploits/48272
- https://avd.aliyun.com/detail?id=AVD-2020-1000001
- https://github.com/Ranwu0/Penetration-Testing-Notes/blob/main/Redis%204.x5.x%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E-Redis%E5%9F%BA%E4%BA%8E%E4%B8%BB%E4%BB%8E%E5%A4%8D%E5%88%B6%E7%9A%84RCE.md
---

# Redis 主从复制命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oJLs7CDN7X-P1sa-IKwRc2CMqblVIHgs3mjYG9vuryjx2tnpJ_kuMdMAlVUXSG8D4A0y2cz7hykJxLWWEZNe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Redis
- **收录日期**：2023-09-11 15:38:59
- **PoC 状态**：Not yet public

## 描述

Redis未授权访问在4.x ～ 5.0.5以前版本下，可以通过master/slave模式加载远程模块，从而通过动态链接库的方式执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/luckyfuture0177/VULOnceMore/blob/main/%E4%B8%AD%E9%97%B4%E4%BB%B6/Redis%E6%9C%AA%E6%8E%88%E6%9D%83%E4%B8%BB%E4%BB%8E%E5%A4%8D%E5%88%B6RCE.md
- https://zhuanlan.zhihu.com/p/1942229473723413538
- https://www.cnblogs.com/xiaozi/p/13089906.html
- https://www.anquanke.com/post/id/234770
- https://comate.baidu.com/zh/page/q9wy2a2iu69
- https://c0okb.github.io/2020/05/03/Redis%E6%BC%8F%E6%B4%9E%E5%88%A9%E7%94%A8/
- https://developer.aliyun.com/article/1226906
- https://www.geekby.site/2019/07/redis%E5%9F%BA%E4%BA%8E%E4%B8%BB%E4%BB%8E%E5%A4%8D%E5%88%B6%E7%9A%84rce%E5%88%A9%E7%94%A8%E6%96%B9%E5%BC%8F/
- https://www.testzero-wz.com/2019/12/02/Redis%E6%9C%AA%E6%8E%88%E6%9D%83%E4%B8%BB%E4%BB%8E%E5%A4%8D%E5%88%B6%E5%8E%9F%E7%90%86%E8%A7%A3%E6%9E%90%E4%B8%8E%E5%AE%9E%E8%B7%B5/
- https://zone.ci/aliyun/ali_highrisk/11697.html
- https://www.pa55w0rd.online/redis/
- https://blog.csdn.net/alankuo/article/details/142737158
- https://www.cnblogs.com/kalixcn/p/18201935
- https://cloud.tencent.com/developer/article/1646400
- https://zhuanlan.zhihu.com/p/113116872
- https://www.rapid7.com/db/modules/exploit/linux/redis/redis_replication_cmd_exec/
- https://medium.com/@knownsec404team/rce-exploits-of-redis-based-on-master-slave-replication-ef7a664ce1d0
- https://www.exploit-db.com/exploits/48272
- https://avd.aliyun.com/detail?id=AVD-2020-1000001
- https://github.com/Ranwu0/Penetration-Testing-Notes/blob/main/Redis%204.x5.x%20%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E-Redis%E5%9F%BA%E4%BA%8E%E4%B8%BB%E4%BB%8E%E5%A4%8D%E5%88%B6%E7%9A%84RCE.md
