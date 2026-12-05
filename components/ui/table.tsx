// Adapted from Origin UI Table, 21st.dev component demo 98.
// https://21st.dev/@originui/components/table
// Preserves the forwardRef table primitives; visual utilities replaced by editorial CSS.
import * as React from "react";
const cn=(...s:(string|undefined)[])=>s.filter(Boolean).join(" ");
export const Table=React.forwardRef<HTMLTableElement,React.HTMLAttributes<HTMLTableElement>>(({className,...props},ref)=><div className="table-scroll"><table ref={ref} className={cn("registry-table",className)} {...props}/></div>);Table.displayName="Table";
export const TableHeader=React.forwardRef<HTMLTableSectionElement,React.HTMLAttributes<HTMLTableSectionElement>>(({className,...props},ref)=><thead ref={ref} className={cn(className)} {...props}/>);TableHeader.displayName="TableHeader";
export const TableBody=React.forwardRef<HTMLTableSectionElement,React.HTMLAttributes<HTMLTableSectionElement>>(({className,...props},ref)=><tbody ref={ref} className={cn(className)} {...props}/>);TableBody.displayName="TableBody";
export const TableRow=React.forwardRef<HTMLTableRowElement,React.HTMLAttributes<HTMLTableRowElement>>(({className,...props},ref)=><tr ref={ref} className={cn(className)} {...props}/>);TableRow.displayName="TableRow";
export const TableHead=React.forwardRef<HTMLTableCellElement,React.ThHTMLAttributes<HTMLTableCellElement>>(({className,...props},ref)=><th ref={ref} className={cn(className)} {...props}/>);TableHead.displayName="TableHead";
export const TableCell=React.forwardRef<HTMLTableCellElement,React.TdHTMLAttributes<HTMLTableCellElement>>(({className,...props},ref)=><td ref={ref} className={cn(className)} {...props}/>);TableCell.displayName="TableCell";
