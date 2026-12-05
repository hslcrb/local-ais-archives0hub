import {readFileSync} from "node:fs";
import {join} from "node:path";
import {parse} from "csv-parse/sync";
import Archive, {type Model,type Weight} from "./archive";
export const dynamic = "force-static";
function read(name:string): Record<string,string>[] {return parse(readFileSync(join(process.cwd(),"data",name)),{columns:true,bom:true,skip_empty_lines:true});}
export default function Page(){
 const models:Model[]=read("local_ai_models_2026-12-05.csv").map(r=>({id:r["HF 모델 ID"],name:r["모델명"],category:r["분야"],region:r["지역"],org:r["공개 조직"],grade:r["공개 등급"],license:r["가중치 라이선스"],files:r["가중치 파일 목록"],card:r["모델 카드"],command:r["전체 다운로드 명령"],status:r["검증 수준"],source:r["출처 URL"],note:r["비고"]}));
 const weights:Weight[]=read("local_ai_direct_weight_files.csv").map(r=>({id:r["모델 ID"],name:r["파일명"],size:r["파일 용량"],url:r["직접 다운로드 URL"],source:r["출처 파일 목록"],note:r["검증 비고"]}));
 return <Archive models={models} weights={weights}/>;
}
